import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { Listing } from '@entities/listing/listing-model';
import { apiUrl } from '@shared/api/api-const';
import { PaginationBase } from '@shared/api/api-model';

@Injectable({
  providedIn: 'root',
})
export class ListingHttpClient {
  #httpClient = inject(HttpClient);

  #apiUrl = `${apiUrl}/listings`;

  getListings$(page = 1, pageSize = 30) {
    return this.#httpClient.get<PaginationBase<Listing>>(this.#apiUrl, {
      params: { page: page, per_page: pageSize },
    });
  }

  getFavoriteListings$(page = 1, pageSize = 30) {
    return this.#httpClient.get<Listing[]>(`${this.#apiUrl}/favorites`, {
      params: { page: page, per_page: pageSize },
    });
  }

  toggleFavorite$(listingId: number) {
    return this.#httpClient.post(`${this.#apiUrl}/${listingId}/favorite`, null);
  }

  removeAllListings$() {
    return this.#httpClient.delete(`${this.#apiUrl}`);
  }
}
