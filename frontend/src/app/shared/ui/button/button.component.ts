import {
  ChangeDetectionStrategy,
  Component,
  computed,
  input,
  ViewEncapsulation,
} from '@angular/core';
import { Alignment, ButtonSize, ButtonVariant } from './button-model';
import { SpinnerComponent } from '../spinner/spinner.component';

@Component({
  selector: 'button[app-button]',
  templateUrl: './button.component.html',
  styleUrl: './button.component.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
  encapsulation: ViewEncapsulation.None,
  host: {
    '[class]': 'classList()',
  },
  imports: [SpinnerComponent],
})
export class ButtonComponent {
  variant = input<ButtonVariant>('default');
  size = input<ButtonSize>('md');
  rounded = input<string>('rounded-xs');
  align = input<Alignment>('left');
  stretch = input<boolean>(false);

  isLoading = input(false);

  classList = computed(() =>
    [
      'app-button',
      this.variant(),
      this.size(),
      this.rounded(),
      this.stretch() ? 'stretch' : '',
      `align-${this.align()}`,
    ].join(' '),
  );
}
