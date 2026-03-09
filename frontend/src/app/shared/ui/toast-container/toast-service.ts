import { Injectable, signal } from '@angular/core';
import { Toast, ToastType } from './toast-model';

@Injectable({ providedIn: 'root' })
export class ToastService {
  readonly #toasts = signal<Toast[]>([]);

  readonly toasts = this.#toasts;

  private generateId(): string {
    return crypto.randomUUID();
  }

  show(message: string, type: ToastType = 'info', duration = 3000): void {
    const id = this.generateId();
    const toast: Toast = { id, message, type, duration };
    this.#toasts.update((list) => [...list, toast]);

    if (duration > 0) {
      setTimeout(() => this.dismiss(id), duration);
    }
  }

  dismiss(id: string): void {
    this.#toasts.update((list) => list.filter((t) => t.id !== id));
  }

  clearAll(): void {
    this.#toasts.set([]);
  }
}
