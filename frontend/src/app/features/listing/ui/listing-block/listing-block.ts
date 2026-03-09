import { CurrencyPipe, DatePipe } from '@angular/common';
import { ChangeDetectionStrategy, Component, input, linkedSignal, output } from '@angular/core';
import { Listing } from '@entities/listing/listing-model';
import { CarouselItemComponentDirective } from '@shared/ui/carousel/carousel-item.directive';
import { CarouselComponent } from '@shared/ui/carousel/carousel.component';

@Component({
  selector: 'app-listing-block',
  imports: [CurrencyPipe, DatePipe, CarouselComponent, CarouselItemComponentDirective],
  templateUrl: './listing-block.html',
  styleUrl: './listing-block.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
  host: { '[attr.data-id]': 'listing().id' },
})
export class ListingBlock {
  listing = input.required<Listing>();
  isFavorite = linkedSignal(() => this.listing().is_favorite);

  carouselConfig = {
    grid: { xs: 1, sm: 1, md: 1, lg: 1, xl: 1 },
  };

  favoriteClicked = output<number>();

  toggleFavorite(event: Event) {
    event.stopPropagation();
    this.isFavorite.update((v) => !v);
    this.favoriteClicked.emit(this.listing().id);
  }
}
