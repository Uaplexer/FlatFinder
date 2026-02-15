import {
  Component,
  computed,
  input,
  signal,
  inject,
  DestroyRef,
  ChangeDetectionStrategy,
} from '@angular/core';

@Component({
  selector: 'app-timer',
  templateUrl: './timer.html',
  styleUrl: './timer.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class TimerComponent {
  #destroyRef = inject(DestroyRef);

  targetTime = input.required<string>();

  targetTimeNumber = computed(() => Date.parse(this.targetTime()));

  now = signal(Date.now());

  remainingMs = computed(() => Math.max(this.targetTimeNumber() - this.now(), 0));

  time = computed(() => {
    const totalSeconds = Math.floor(this.remainingMs() / 1000);

    const minutes = Math.floor(totalSeconds / 60);
    const seconds = totalSeconds % 60;

    return `${minutes}m ${seconds.toString().padStart(2, '0')}s`;
  });

  constructor() {
    const id = setInterval(() => {
      this.now.set(Date.now());
    }, 1000);

    this.#destroyRef.onDestroy(() => clearInterval(id));
  }
}
