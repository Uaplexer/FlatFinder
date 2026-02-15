import { ActivatedRouteSnapshot, Routes } from '@angular/router';
import { ListingsPage } from '@pages/listings-page/listings-page';
import { ListingHttpClient } from '@features/listing/api/listing-http-client';
import { inject } from '@angular/core';
import { ListingAdminPage } from '@pages/listing-admin-page/listing-admin-page';
import { RequestHttpClient } from '@features/request/api/request-http-client';
import { ListingsFavoritePage } from '@pages/listings-favorite-page/listings-favorite-page';

const listings = (route: ActivatedRouteSnapshot) => {
  const page = route.queryParams['page'] || 1;
  return inject(ListingHttpClient).getListings$(Number(page), 30);
};

const initialRequests = (route: ActivatedRouteSnapshot) => {
  return inject(RequestHttpClient).getAll$();
};

export const routes: Routes = [
  { path: '', pathMatch: 'full', redirectTo: 'listings' },
  {
    path: 'listings',
    loadComponent: () => import('@pages/listings-page/listings-page').then((m) => m.ListingsPage),
    resolve: { listings },
    runGuardsAndResolvers: 'paramsOrQueryParamsChange',
  },
  {
    path: 'favorites',
    loadComponent: () =>
      import('@pages/listings-favorite-page/listings-favorite-page').then(
        (m) => m.ListingsFavoritePage,
      ),
  },
  {
    path: 'requests',
    resolve: { initialRequests },
    loadComponent: () =>
      import('@pages/listing-request-page/listing-request-page').then((m) => m.ListingRequestPage),
  },
  {
    path: 'admin',
    loadComponent: () =>
      import('@pages/listing-admin-page/listing-admin-page').then((m) => m.ListingAdminPage),
  },
];
