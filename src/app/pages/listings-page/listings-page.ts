import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';
import { Listing } from '@entities/listing/listing-model';
import { PaginationBase } from '@shared/api/api-model';
import { ListingBlock } from '@features/listing/ui/listing-block/listing-block';
import { PaginationComponent } from '@shared/ui/pagination/pagination.component';
import { Router } from '@angular/router';
import { ListingHttpClient } from '@features/listing/api/listing-http-client';
import { first } from 'rxjs';

@Component({
  selector: 'app-listings-page',
  imports: [ListingBlock, PaginationComponent],
  templateUrl: './listings-page.html',
  styleUrl: './listings-page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
  host: { class: 'container' },
})
export class ListingsPage {
  #router = inject(Router);
  #listingHttpClient = inject(ListingHttpClient);

  listings = input.required<PaginationBase<Listing>>();

  onPageChange(page: number) {
    this.#router.navigate([], { queryParams: { page }, queryParamsHandling: 'merge' });
  }

  onFavoriteClicked(listingId: number) {
    this.#listingHttpClient.toggleFavorite$(listingId).pipe(first()).subscribe();
  }
}
