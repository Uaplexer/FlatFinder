import { Component, input } from '@angular/core';
import { Listing } from '@entities/listing/listing-model';
import { ListingBlock } from '@features/listing/ui/listing-block/listing-block';

@Component({
  selector: 'app-listings-favorite-page',
  imports: [ListingBlock],
  templateUrl: './listings-favorite-page.html',
  styleUrl: './listings-favorite-page.scss',
  host: { class: 'container' },
})
export class ListingsFavoritePage {
  listings = input.required<Listing[]>();
}
