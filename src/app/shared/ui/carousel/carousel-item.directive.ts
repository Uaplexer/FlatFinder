import { Directive } from '@angular/core';

@Directive({
  selector: '[appCarouselItem]',
  host: {
    class: 'carousel-item',
  },
})
export class CarouselItemComponentDirective {}
