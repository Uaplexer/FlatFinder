export interface PaginationBase<T> {
  items: T[];
  page: number;
  page_size: number;
  total: number;
  total_pages: number;
}
