import { ActivatedRouteSnapshot, Routes } from '@angular/router';
import { ListingHttpClient } from '@features/listing/api/listing-http-client';
import { inject } from '@angular/core';
import { RequestHttpClient } from '@features/request/api/request-http-client';

const listings = (route: ActivatedRouteSnapshot) => {
  const page = route.queryParams['page'] || 1;
  return inject(ListingHttpClient).getListings$(Number(page), 30);
};

const favoriteListings = (route: ActivatedRouteSnapshot) => {
  return inject(ListingHttpClient).getFavoriteListings$(1, 1000);
};

const initialRequests = () => {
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
    resolve: { listings: favoriteListings },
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
