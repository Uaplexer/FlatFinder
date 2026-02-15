import { Component, inject, input } from '@angular/core';
import { Listing } from '@entities/listing/listing-model';
import { PaginationBase } from '@shared/api/api-model';
import { ListingBlock } from '@features/listing/ui/listing-block/listing-block';
import { PaginationComponent } from '@shared/ui/pagination/pagination.component';
import { Router } from '@angular/router';

@Component({
  selector: 'app-listings-page',
  imports: [ListingBlock, PaginationComponent],
  templateUrl: './listings-page.html',
  styleUrl: './listings-page.scss',
  host: { class: 'container' },
})
export class ListingsPage {
  listings = input.required<PaginationBase<Listing>>();

  #router = inject(Router);

  onPageChange(page: number) {
    this.#router.navigate([], { queryParams: { page }, queryParamsHandling: 'merge' });
  }
}
