import { Component, computed, ElementRef, inject, output, signal } from '@angular/core';

import { ListingRequestFormModel } from './listing-request-form-model';
import { Field, form, max, min, required, validate } from '@angular/forms/signals';
import { InputComponent } from '@shared/ui/input/input.component';
import { first, Observable } from 'rxjs';
import { ButtonComponent } from '@shared/ui/button/button.component';
import { RequestHttpClient } from '@features/request/api/request-http-client';
import { SelectComponent } from '@shared/ui/select/select.component';

@Component({
  selector: 'form[app-listing-request-form]',
  imports: [Field, InputComponent, ButtonComponent, SelectComponent],
  templateUrl: './listing-request-form.html',
  styleUrl: './listing-request-form.scss',
  host: {
    '(submit)': 'submit($event)',
  },
})
export class ListingRequestForm {
  readonly elementRef = inject<ElementRef<HTMLFormElement>>(ElementRef);
  readonly #requestHttpClient = inject(RequestHttpClient);

  onValidSubmit = output<Observable<object>>();

  listingRequestModel = signal<ListingRequestFormModel>({
    check_interval_minutes: 5,
    sort_by: 'date_created',
    estate_types: { house: false, apartment: true },
    distribution_types: { rent: true, buy: false },
    country_code: 'de',
    state: '',
    city: '',
    price_min: 0,
    price_max: 660,
    living_space_min: 1,
    living_space_max: 1,
  });

  listingForm = form(this.listingRequestModel, (schemaPath) => {
    min(schemaPath.price_min, 0, { message: 'Price must be at least 0' });
    min(schemaPath.price_max, 0, { message: 'Price must be at least 0' });
    min(schemaPath.living_space_min, 1, { message: 'Living space must be at least 1' });
    min(schemaPath.living_space_max, 1, { message: 'Living space must be at least 1' });

    max(schemaPath.price_max, 10000000, { message: 'Price must be at most 10,000,000' });
    max(schemaPath.living_space_max, 10000, { message: 'Living space must be at most 10,000' });

    required(schemaPath.country_code, { message: 'Country code is required' });
    required(schemaPath.state, { message: 'State is required' });
    required(schemaPath.city, { message: 'City is required' });

    validate(schemaPath.estate_types, ({ value, valueOf }) => {
      if (valueOf(schemaPath.estate_types.house) || valueOf(schemaPath.estate_types.apartment)) {
        return null;
      }
      return { kind: 'estate_type', message: 'At least one estate type should be selected' };
    });

    validate(schemaPath.distribution_types, ({ value, valueOf }) => {
      if (
        valueOf(schemaPath.distribution_types.rent) ||
        valueOf(schemaPath.distribution_types.buy)
      ) {
        return null;
      }
      return { kind: 'estate_type', message: 'At least one distribution type should be selected' };
    });
  });

  estateTypes = computed(() => {
    const estateTypeValue = this.listingForm.estate_types().value() as Record<string, boolean>;
    return Object.keys(estateTypeValue).filter((key) => estateTypeValue[key]);
  });

  distributionTypes = computed(() => {
    const distributionTypeValue = this.listingForm.distribution_types().value() as Record<
      string,
      boolean
    >;
    return Object.keys(distributionTypeValue).filter((key) => distributionTypeValue[key]);
  });

  submit(event: Event) {
    event.preventDefault();

    if (this.listingForm().valid()) {
      const payload = {
        ...this.listingForm().value(),
        estate_types: this.estateTypes(),
        distribution_types: this.distributionTypes(),
      };

      this.onValidSubmit.emit(this.#requestHttpClient.requestListingsCrawl$(payload).pipe(first()));
    }
  }
}
