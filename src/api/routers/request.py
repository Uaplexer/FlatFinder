from json import loads

from fastapi import APIRouter
from fastapi.params import Query
from starlette.websockets import WebSocket, WebSocketDisconnect

from src.infrastructure.redis.di import Redis
from src.application.listing.schemas import PostListingQueryRequest
from src.application.request.service import RequestServ

router = APIRouter()


@router.get('')
async def get_all(request_service: RequestServ):
    return await request_service.get_all()


@router.post('')
async def create_request(
        redis: Redis,
        request_service: RequestServ,
        query: PostListingQueryRequest,
        check_interval_minutes: int = Query(...)
):
    request_obj = await request_service.create_request(
        query.__dict__,
        check_interval_minutes
    )

    await redis.enqueue_job(
        "orchestrate_request_cycle",
        request_obj.id,
        check_interval_minutes
    )

    return request_obj


@router.delete('')
async def delete_all_requests(request_service: RequestServ):
    await request_service.delete_all()

@router.websocket("/all")
async def websocket_all_requests(
        websocket: WebSocket,
        redis: Redis):
    await websocket.accept()

    pubsub = redis.pubsub()

    request_pattern = 'request_events:*'
    request_source_pattern = 'request_source_events:*'

    await pubsub.psubscribe(request_pattern, request_source_pattern)

    requests_state: dict[int, dict] = {}

    try:
        async for message in pubsub.listen():
            if message["type"] != "pmessage":
                continue

            channel = message["channel"]
            data = message["data"]

            if isinstance(channel, bytes):
                channel = channel.decode()

            if isinstance(data, bytes):
                data = loads(data.decode())

            if channel.startswith("request_events:"):
                request_id = data.get("id")
                if not request_id:
                    continue

                if request_id in requests_state:
                    requests_state[request_id].update(data)
                else:
                    requests_state[request_id] = {**data, "sources": []}

                await websocket.send_json(requests_state[request_id])

            elif channel.startswith("request_source_events:"):
                source_id = data.get("id")
                request_id = data.get("request_id")
                if not source_id or not request_id:
                    continue

                if request_id not in requests_state:
                    requests_state[request_id] = {"id": request_id, "sources": []}

                sources = requests_state[request_id]["sources"]

                for i, src in enumerate(sources):
                    if src["id"] == source_id:
                        sources[i] = data
                        break
                else:
                    sources.append(data)

                await websocket.send_json(requests_state[request_id])

    except WebSocketDisconnect:
        ...
    except Exception as e:
        print(f"Global WS Error: {e}")
    finally:
        await pubsub.punsubscribe(request_pattern, request_source_pattern)
        await pubsub.close()
