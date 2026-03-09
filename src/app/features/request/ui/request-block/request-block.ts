import { DatePipe } from '@angular/common';
import { ChangeDetectionStrategy, Component, input, OnInit } from '@angular/core';
import { ListingRequest } from '@entities/request/request-model';

import { provideIcons, NgIcon } from '@ng-icons/core';
import { lucideRefreshCw, lucideMapPin, lucideEllipsisVertical } from '@ng-icons/lucide';
import { TimerComponent } from '@shared/ui/timer/timer';

@Component({
  selector: 'app-request-block',
  imports: [NgIcon, DatePipe, TimerComponent],
  providers: [
    provideIcons({
      lucideRefreshCw,
      lucideMapPin,
      lucideEllipsisVertical,
    }),
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  templateUrl: './request-block.html',
  styleUrl: './request-block.scss',
})
export class RequestBlock implements OnInit {
  request = input.required<ListingRequest>();

  ngOnInit() {
    console.log(this.request());
  }
}
