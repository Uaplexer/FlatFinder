import {
  ChangeDetectionStrategy,
  Component,
  computed,
  contentChildren,
  ElementRef,
  inject,
  input,
  OnInit,
  PLATFORM_ID,
  viewChild,
} from '@angular/core';
import { CarouselItemComponentDirective } from './carousel-item.directive';
import { Breakpoints, CarouselConfig } from './carousel.model';
import { isPlatformBrowser } from '@angular/common';

const CAROUSEL_GAP_PX = 16;

@Component({
  selector: 'app-carousel',
  templateUrl: './carousel.component.html',
  styleUrl: './carousel.component.sass',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class CarouselComponent implements OnInit {
  platformId = inject(PLATFORM_ID);

  config = input.required<Partial<CarouselConfig>>();

  carouselRef = viewChild.required<ElementRef<HTMLDivElement>>('carousel');

  items = contentChildren(CarouselItemComponentDirective, { read: ElementRef });

  showArrows = computed(() => this.items().length > this.grid.xs);

  gridBreakpoints = { xs: 440, sm: 780, md: 1240, lg: 1440, xl: 1680 };
  grid = { xs: 1, sm: 1, md: 1, lg: 1, xl: 1 };

  ngOnInit() {
    const { grid, gridBreakpoints } = this.config();

    this.grid = grid ?? this.grid;
    this.gridBreakpoints = gridBreakpoints ?? this.gridBreakpoints;

    if (isPlatformBrowser(this.platformId)) {
      this.#applyMediaQueries();
    }
  }

  scrollLeft() {
    this.carouselRef().nativeElement.scrollBy({
      left: -(this.#getCarouselItemWidth() + CAROUSEL_GAP_PX),
      behavior: 'smooth',
    });
  }

  scrollRight() {
    this.carouselRef().nativeElement.scrollBy({
      left: this.#getCarouselItemWidth() + CAROUSEL_GAP_PX,
      behavior: 'smooth',
    });
  }

  #applyMediaQueries() {
    const objectKeys = Object.keys(this.grid) as (keyof Breakpoints)[];
    let css = '';

    for (const key of objectKeys) {
      const itemsCount = this.grid[key];

      css += `
      @media screen and (min-width: ${this.gridBreakpoints[key]}px) {
        .carousel-item {
          flex: 0 0 calc((100% - ${(itemsCount - 1) * CAROUSEL_GAP_PX}px) / ${itemsCount});
        }
      }
    `;
    }

    const styleTag = document.createElement('style');
    styleTag.innerHTML = css;
    document.head.appendChild(styleTag);
  }

  #getCarouselItemWidth() {
    return this.items()[0].nativeElement.getBoundingClientRect().width;
  }
}
