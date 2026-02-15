export type sortBy = 'date_created' | 'price';

export interface ListingRequestFormModel {
  check_interval_minutes: number;
  sort_by: sortBy;
  estate_types: { house: boolean; apartment: boolean };
  distribution_types: { rent: boolean; buy: boolean };
  country_code: string;
  state: string;
  city: string;
  price_min: number;
  price_max: number;
  living_space_min: number;
  living_space_max: number;
}
