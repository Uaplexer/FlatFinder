import { environment } from 'src/app/environments/environment.dev';

export const apiUrl = environment.apiUrl;
export const wsUrl = environment.apiUrl.replace(/^http/, 'ws');
