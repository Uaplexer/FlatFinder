import { CurrencyPipe, DatePipe } from '@angular/common';
import { Component, input } from '@angular/core';
import { Listing } from '@entities/listing/listing-model';
import { CarouselItemComponentDirective } from '@shared/ui/carousel/carousel-item.directive';
import { CarouselComponent } from '@shared/ui/carousel/carousel.component';

@Component({
  selector: 'app-listing-block',
  imports: [CurrencyPipe, DatePipe, CarouselComponent, CarouselItemComponentDirective],
  templateUrl: './listing-block.html',
  styleUrl: './listing-block.scss',
})
export class ListingBlock {
  listing = input.required<Listing>();

  carouselConfig = {
    grid: { xs: 1, sm: 1, md: 1, lg: 1, xl: 1 },
  };
}
