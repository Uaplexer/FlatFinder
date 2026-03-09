import { ChangeDetectionStrategy, Component, input } from '@angular/core';

@Component({
  selector: 'app-spinner',
  template: `<div
    [style.width.px]="diameter()"
    [style.height.px]="diameter()"
    class="spinner"
  ></div>`,
  styleUrl: './spinner.component.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class SpinnerComponent {
  diameter = input<number>(32);
}
