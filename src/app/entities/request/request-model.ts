import { ListingRequestFormModel } from '@features/listing/ui/listing-request-form/listing-request-form-model';

export enum RequestStatus {
  Active = 'active',
  Paused = 'paused',
  Stopped = 'stopped',
  Failed = 'failed',
}

export interface ListingRequestSource {
  id: number;
  crawler_name: string;
  status: RequestStatus;

  found_new: number;

  started_at: string;
  finished_at: string;

  error_message: string;

  request_id: number;
}

export interface ListingRequest {
  id: number;
  query?: Partial<ListingRequestFormModel>;
  status: RequestStatus;
  found_new: number;

  interval_minutes: number;
  next_cycle: string;

  sources_total: number;
  sources_finished: number;
  sources: ListingRequestSource[];
}
