export interface ListingRequestFormModel {
  check_interval_minutes: number;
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

export interface ListingRequestFormPayload {
  check_interval_minutes: number;
  estate_types: string[];
  distribution_types: string[];
  country_code: string;
  state: string;
  city: string;
  price_min: number;
  price_max: number;
  living_space_min: number;
  living_space_max: number;
}
