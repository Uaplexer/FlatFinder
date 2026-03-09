import {
  Component,
  computed,
  inject,
  input,
  OnInit,
  OnDestroy,
  signal,
  viewChild,
  ChangeDetectionStrategy,
} from '@angular/core';
import { ButtonComponent } from '@shared/ui/button/button.component';
import { finalize } from 'rxjs';
import { ToastService } from '@shared/ui/toast-container/toast-service';
import { ListingRequestForm } from '@features/listing/ui/listing-request-form/listing-request-form';
import { ListingRequestFormPayload } from '@features/listing/ui/listing-request-form/listing-request-form-model';
import { RequestBlock } from '@features/request/ui/request-block/request-block';
import { ListingRequest } from '@entities/request/request-model';
import { WebsocketService } from '@core/api/websocket-service';
import { RequestHttpClient } from '@features/request/api/request-http-client';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { wsUrl } from '@shared/api/api-const';

@Component({
  selector: 'app-listing-request-page',
  imports: [ButtonComponent, ListingRequestForm, RequestBlock],
  templateUrl: './listing-request-page.html',
  styleUrl: './listing-request-page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
  host: { class: 'container' },
  providers: [WebsocketService],
})
export class ListingRequestPage implements OnInit, OnDestroy {
  #ws = inject(WebsocketService);
  #toastService = inject(ToastService);
  #requestHttpClient = inject(RequestHttpClient);

  initialRequests = input.required<ListingRequest[]>();
  formComponent = viewChild.required<ListingRequestForm>(ListingRequestForm);

  requests = signal<Map<number, ListingRequest>>(new Map());
  requestValues = computed(() => Array.from(this.requests().values()));

  constructor() {
    this.#ws.connect(`${wsUrl}/requests/all`);

    this.#ws
      .listen<ListingRequest>()
      .pipe(takeUntilDestroyed())
      .subscribe((request: ListingRequest) => {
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

  ngOnDestroy() {
    this.#ws.disconnect();
  }

  handleFormSubmit(payload: ListingRequestFormPayload): void {
    this.#requestHttpClient
      .requestListingsCrawl$(payload)
      .pipe(finalize(() => this.#closePopover()))
      .subscribe({
        next: () => this.#toastService.show('Crawling successfully started', 'success'),
        error: () => this.#toastService.show('Failed to start crawling', 'error'),
      });
  }

  #closePopover(): void {
    this.formComponent().elementRef.nativeElement.hidePopover();
  }
}
