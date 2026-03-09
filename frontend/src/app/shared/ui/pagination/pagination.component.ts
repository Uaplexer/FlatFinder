import { ChangeDetectionStrategy, Component, computed, input, output } from '@angular/core';

@Component({
  selector: 'app-pagination',
  templateUrl: './pagination.component.html',
  styleUrl: './pagination.component.sass',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class PaginationComponent {
  totalAmount = input.required<number>();

  pageSize = input(10);
  offset = input(2);

  currentPage = input(1);

  pageChanges = output<number>();

  totalPages = computed(() => Math.ceil(this.totalAmount() / this.pageSize()));

  onPageChange(page: number) {
    if (page === this.currentPage()) return;
    this.pageChanges.emit(page);
  }

  pages = computed(() => {
    const current = this.currentPage();
    const offset = this.offset();

    const start = Math.max(1, current - offset);
    const end = Math.min(this.totalPages(), current + offset);

    return Array.from({ length: end - start + 1 }, (_, i) => start + i).map((page) => ({
      value: page,
      id: `page-${page}`,
    }));
  });
}
