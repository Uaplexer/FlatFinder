import { Component, computed, inject, input, signal, viewChild } from '@angular/core';
import { ButtonComponent } from '@shared/ui/button/button.component';
import { finalize, Observable } from 'rxjs';
import { ToastService } from '@shared/ui/toast-container/toast-service';
import { ListingRequestForm } from '@features/listing/ui/listing-request-form/listing-request-form';
import { RequestBlock } from '@features/request/ui/request-block/request-block';
import { ListingRequest } from '@entities/request/request-model';
import { WebsocketService } from '@core/api/websocket-service';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';

@Component({
  selector: 'app-listing-request-page',
  imports: [ButtonComponent, ListingRequestForm, RequestBlock],
  templateUrl: './listing-request-page.html',
  styleUrl: './listing-request-page.scss',
  host: { class: 'container' },
})
export class ListingRequestPage {
  initialRequests = input.required<ListingRequest[]>();
  formComponent = viewChild.required<ListingRequestForm>(ListingRequestForm);

  #ws = inject(WebsocketService);
  #toastService = inject(ToastService);

  requests = signal<Map<number, ListingRequest>>(new Map());
  requestValues = computed(() => Array.from(this.requests().values()));

  constructor() {
    this.#ws.connect('ws://localhost:8000/api/v1/requests/all');

    this.#ws
      .listen<ListingRequest>()
      .pipe(takeUntilDestroyed())
      .subscribe((request: ListingRequest) => {
        console.log(request);

        this.requests.update((prev) => {
          const next = new Map(prev);
          next.set(Number(request.id), request);
          return next;
        });
      });
  }

  ngOnInit() {
    this.requests.set(new Map(this.initialRequests().map((request) => [request.id, request])));
  }

  handleFormSubmit(stream$: Observable<object>): void {
    stream$.pipe(finalize(() => this.#closePopover())).subscribe({
      next: () => this.#toastService.show('Crawling successfully started', 'success'),
      error: () => this.#toastService.show('Failed to start crawling', 'error'),
    });
  }

  #closePopover(): void {
    this.formComponent().elementRef.nativeElement.hidePopover();
  }
}
