import {
  Component,
  ChangeDetectionStrategy,
  signal,
  input,
  TemplateRef,
  ContentChild,
  inject,
  ElementRef,
  model,
} from '@angular/core';

import { FormValueControl } from '@angular/forms/signals';
import { NgTemplateOutlet } from '@angular/common';
import { ClickOutsideDirective } from '@shared/directives/click-outside/click-outside.directive';

export interface SelectOption<T = unknown> {
  label: string;
  value: T;
  disabled?: boolean;
}

@Component({
  selector: 'app-select',
  changeDetection: ChangeDetectionStrategy.OnPush,
  imports: [NgTemplateOutlet, ClickOutsideDirective],
  templateUrl: './select.component.html',
  styleUrl: './select.component.sass',
})
export class SelectComponent<T = unknown> implements FormValueControl<T | null> {
  readonly value = model<T | null>(null);

  options = input.required<SelectOption<T>[]>();
  placeholder = input<string>('Select...');
  size = input<string>('base');

  elementRef = inject(ElementRef);

  @ContentChild(TemplateRef) template?: TemplateRef<unknown>;

  isOpened = signal(false);

  selectedOption = signal<SelectOption<T> | null>(null);

  toggle(): void {
    this.isOpened.update((v) => !v);
  }

  select(opt: SelectOption<T>): void {
    if (opt.disabled) return;

    this.value.set(opt.value);
    this.selectedOption.set(opt);

    this.isOpened.set(false);
  }

  onClickOutside(): void {
    this.isOpened.set(false);
  }
}
