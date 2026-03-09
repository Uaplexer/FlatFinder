export type ToastType = 'success' | 'error' | 'info' | 'warning';

export interface Toast {
  readonly id: string;
  readonly message: string;
  readonly type: ToastType;
  readonly duration: number; // ms
}
