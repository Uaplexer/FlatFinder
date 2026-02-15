import {
  ChangeDetectionStrategy,
  Component,
  computed,
  input,
  ViewEncapsulation,
} from '@angular/core';

@Component({
  selector: 'input[app-input]',
  template: '',
  styleUrl: './input.component.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
  encapsulation: ViewEncapsulation.None,
  host: {
    '[class]': 'classList()',
  },
})
export class InputComponent {
  size = input<string>('base');
  classList = computed(() => ['app-input', `size-${this.size()}`]);
}
