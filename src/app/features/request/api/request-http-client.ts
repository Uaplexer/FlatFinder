import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { apiUrl } from '@shared/api/api-const';

@Injectable({ providedIn: 'root' })
export class RequestHttpClient {
  #httpClient = inject(HttpClient);

  #apiUrl = `${apiUrl}/requests`;

  getAll$() {
    return this.#httpClient.get(this.#apiUrl);
  }

  deleteAll$() {
    return this.#httpClient.delete(this.#apiUrl);
  }

  requestListingsCrawl$(params: any) {
    return this.#httpClient.post(`${this.#apiUrl}`, null, {
      params: {
        country_code: params.country_code,
        state: params.state,
        city: params.city,
        price_min: params.price_min,
        price_max: params.price_max,
        living_space_min: params.living_space_min,
        living_space_max: params.living_space_max,
        estate_types: params.estate_types,
        distribution_types: params.distribution_types,
        sort_by: params.sort_by,
        check_interval_minutes: params.check_interval_minutes,
      },
    });
  }
}
