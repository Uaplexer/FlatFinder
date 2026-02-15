from enum import Enum


class RequestStatus(str, Enum):
    running = "running"
    paused = "paused"
    pending = "pending"
    stopped = "stopped"
    failed = "failed"
