export interface Listing {
  id: string;
  title: string;
  description: string;

  url: string;

  portal: string;

  price: number;

  living_space_m2: number;
  rooms: number;

  created_at: string;

  images?: ListingImage[];
}

export interface ListingImage {
  url: string;
  type?: string;
  order_index: number;
}
