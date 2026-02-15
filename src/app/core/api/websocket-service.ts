import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { webSocket, WebSocketSubject } from 'rxjs/webSocket';

@Injectable({ providedIn: 'root' })
export class WebsocketService {
  #socket?: WebSocketSubject<any>;

  connect(url: string): void {
    if (!this.#socket || this.#socket.closed) {
      this.#socket = webSocket(url);
    }
  }

  listen<T = any>(): Observable<T> {
    if (!this.#socket) {
      throw new Error('Socket not connected');
    }
    return this.#socket.asObservable();
  }

  send(data: any): void {
    this.#socket?.next(data);
  }

  disconnect(): void {
    this.#socket?.complete();
    this.#socket = undefined;
  }
}
