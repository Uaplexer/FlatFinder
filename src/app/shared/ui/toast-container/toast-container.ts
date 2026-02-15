import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { ToastService } from './toast-service';
import { NgIcon, provideIcons } from '@ng-icons/core';

import {
  lucideCircleCheckBig,
  lucideCircleX,
  lucideInfo,
  lucideCircleAlert,
  lucideX,
} from '@ng-icons/lucide';

@Component({
  selector: 'app-toast-container',
  imports: [NgIcon],
  providers: [
    provideIcons({
      lucideCircleCheckBig,
      lucideCircleX,
      lucideInfo,
      lucideCircleAlert,
      lucideX,
    }),
  ],
  templateUrl: './toast-container.html',
  styleUrl: './toast-container.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
  host: {
    class: 'toast-container',
    role: 'region',
    'aria-live': 'polite',
    'aria-atomic': 'false',
  },
})
export class ToastContainerComponent {
  ICON_MAP: Record<string, string> = {
    success: 'lucideCircleCheckBig',
    error: 'lucideCircleX',
    warning: 'lucideCircleAlert',
    info: 'lucideInfo',
  };
  toastService = inject(ToastService);
}
