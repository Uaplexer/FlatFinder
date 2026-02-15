import { Component, inject } from '@angular/core';
import { ListingHttpClient } from '@features/listing/api/listing-http-client';
import { ButtonComponent } from '@shared/ui/button/button.component';
import { ToastService } from '@shared/ui/toast-container/toast-service';
import { first } from 'rxjs';

@Component({
  selector: 'app-listing-admin-page',
  imports: [ButtonComponent],
  templateUrl: './listing-admin-page.html',
  styleUrl: './listing-admin-page.scss',
  host: { class: 'container' },
})
export class ListingAdminPage {
  #listingHtppClient = inject(ListingHttpClient);
  #toastService = inject(ToastService);

  removeAllListings() {
    this.#listingHtppClient
      .removeAllListings$()
      .pipe(first())
      .subscribe({
        complete: () => this.#toastService.show('All listings successfully removed', 'success'),
      });
  }
}
