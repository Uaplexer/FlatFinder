import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';

import { NgIcon, provideIcons } from '@ng-icons/core';
import {
  lucideHouse,
  lucideNotebook,
  lucideArrowLeftRight,
  lucideHeart,
  lucideMap,
  lucideChartNoAxesCombined,
  lucideMonitorCog,
  lucideBell,
  lucideSearch,
  lucideFunnel,
} from '@ng-icons/lucide';
import { InputComponent } from '@shared/ui/input/input.component';

@Component({
  selector: 'header[app-header]',
  imports: [RouterLink, RouterLinkActive, NgIcon, InputComponent],
  templateUrl: './header.html',
  styleUrl: './header.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
  providers: [
    provideIcons({
      lucideHouse,
      lucideNotebook,
      lucideArrowLeftRight,
      lucideHeart,
      lucideMap,
      lucideChartNoAxesCombined,
      lucideMonitorCog,
      lucideSearch,
      lucideFunnel,
      lucideBell,
    }),
  ],
})
export class Header {
  headerLinks = [
    { name: 'Listings', href: 'listings', icon: 'lucideNotebook' },
    { name: 'Requests', href: 'requests', icon: 'lucideArrowLeftRight' },
    { name: 'Favorites', href: 'favorites', icon: 'lucideHeart' },
    { name: 'Map', href: 'map', icon: 'lucideMap' },
    { name: 'Analytics', href: 'analytics', icon: 'lucideChartNoAxesCombined' },
    { name: 'Admin panel', href: 'admin', icon: 'lucideMonitorCog' },
  ];
}
