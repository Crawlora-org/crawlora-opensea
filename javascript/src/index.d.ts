import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class OpenSeaClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  activity(params?: OperationParamsMap["opensea-activity"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["opensea-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chains(params?: OperationParamsMap["opensea-chains"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collection(params: OperationParamsMap["opensea-collection"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionActivity(params: OperationParamsMap["opensea-collection-activity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionBestDeals(params: OperationParamsMap["opensea-collection-best-deals"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionChart(params: OperationParamsMap["opensea-collection-chart"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionDepth(params: OperationParamsMap["opensea-collection-depth"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionHolders(params: OperationParamsMap["opensea-collection-holders"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionItems(params: OperationParamsMap["opensea-collection-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionOffers(params: OperationParamsMap["opensea-collection-offers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionRarestItems(params: OperationParamsMap["opensea-collection-rarest-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionSearchItems(params: OperationParamsMap["opensea-collection-search-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionSocialProof(params: OperationParamsMap["opensea-collection-social-proof"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionTopSales(params: OperationParamsMap["opensea-collection-top-sales"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionTraitOffers(params: OperationParamsMap["opensea-collection-trait-offers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionTraits(params: OperationParamsMap["opensea-collection-traits"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collections(params: OperationParamsMap["opensea-collections"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  drops(params?: OperationParamsMap["opensea-drops"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  item(params: OperationParamsMap["opensea-item"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemActivity(params: OperationParamsMap["opensea-item-activity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemChart(params: OperationParamsMap["opensea-item-chart"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemDepth(params: OperationParamsMap["opensea-item-depth"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemListings(params: OperationParamsMap["opensea-item-listings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemOffers(params: OperationParamsMap["opensea-item-offers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemOwners(params: OperationParamsMap["opensea-item-owners"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  mostWatched(params?: OperationParamsMap["opensea-most-watched"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  profile(params: OperationParamsMap["opensea-profile"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  profileActivity(params: OperationParamsMap["opensea-profile-activity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  profileCollections(params: OperationParamsMap["opensea-profile-collections"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  profileCreated(params: OperationParamsMap["opensea-profile-created"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  profileItems(params: OperationParamsMap["opensea-profile-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  profileSearchItems(params: OperationParamsMap["opensea-profile-search-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rankings(params?: OperationParamsMap["opensea-rankings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchCollections(params: OperationParamsMap["opensea-search-collections"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  topMovers(params?: OperationParamsMap["opensea-top-movers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  activity(params?: OperationParamsMap["opensea-activity"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["opensea-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chains(params?: OperationParamsMap["opensea-chains"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collection(params: OperationParamsMap["opensea-collection"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionActivity(params: OperationParamsMap["opensea-collection-activity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionBestDeals(params: OperationParamsMap["opensea-collection-best-deals"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionChart(params: OperationParamsMap["opensea-collection-chart"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionDepth(params: OperationParamsMap["opensea-collection-depth"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionHolders(params: OperationParamsMap["opensea-collection-holders"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionItems(params: OperationParamsMap["opensea-collection-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionOffers(params: OperationParamsMap["opensea-collection-offers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionRarestItems(params: OperationParamsMap["opensea-collection-rarest-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionSearchItems(params: OperationParamsMap["opensea-collection-search-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionSocialProof(params: OperationParamsMap["opensea-collection-social-proof"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionTopSales(params: OperationParamsMap["opensea-collection-top-sales"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionTraitOffers(params: OperationParamsMap["opensea-collection-trait-offers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionTraits(params: OperationParamsMap["opensea-collection-traits"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collections(params: OperationParamsMap["opensea-collections"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  drops(params?: OperationParamsMap["opensea-drops"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  item(params: OperationParamsMap["opensea-item"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemActivity(params: OperationParamsMap["opensea-item-activity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemChart(params: OperationParamsMap["opensea-item-chart"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemDepth(params: OperationParamsMap["opensea-item-depth"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemListings(params: OperationParamsMap["opensea-item-listings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemOffers(params: OperationParamsMap["opensea-item-offers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemOwners(params: OperationParamsMap["opensea-item-owners"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  mostWatched(params?: OperationParamsMap["opensea-most-watched"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  profile(params: OperationParamsMap["opensea-profile"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  profileActivity(params: OperationParamsMap["opensea-profile-activity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  profileCollections(params: OperationParamsMap["opensea-profile-collections"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  profileCreated(params: OperationParamsMap["opensea-profile-created"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  profileItems(params: OperationParamsMap["opensea-profile-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  profileSearchItems(params: OperationParamsMap["opensea-profile-search-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rankings(params?: OperationParamsMap["opensea-rankings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchCollections(params: OperationParamsMap["opensea-search-collections"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  topMovers(params?: OperationParamsMap["opensea-top-movers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  activity(...args: OperationRequestArgs<"opensea-activity">): Promise<OperationResponseMap["opensea-activity"]>;
  categories(...args: OperationRequestArgs<"opensea-categories">): Promise<OperationResponseMap["opensea-categories"]>;
  chains(...args: OperationRequestArgs<"opensea-chains">): Promise<OperationResponseMap["opensea-chains"]>;
  collection(...args: OperationRequestArgs<"opensea-collection">): Promise<OperationResponseMap["opensea-collection"]>;
  collectionActivity(...args: OperationRequestArgs<"opensea-collection-activity">): Promise<OperationResponseMap["opensea-collection-activity"]>;
  collectionBestDeals(...args: OperationRequestArgs<"opensea-collection-best-deals">): Promise<OperationResponseMap["opensea-collection-best-deals"]>;
  collectionChart(...args: OperationRequestArgs<"opensea-collection-chart">): Promise<OperationResponseMap["opensea-collection-chart"]>;
  collectionDepth(...args: OperationRequestArgs<"opensea-collection-depth">): Promise<OperationResponseMap["opensea-collection-depth"]>;
  collectionHolders(...args: OperationRequestArgs<"opensea-collection-holders">): Promise<OperationResponseMap["opensea-collection-holders"]>;
  collectionItems(...args: OperationRequestArgs<"opensea-collection-items">): Promise<OperationResponseMap["opensea-collection-items"]>;
  collectionOffers(...args: OperationRequestArgs<"opensea-collection-offers">): Promise<OperationResponseMap["opensea-collection-offers"]>;
  collectionRarestItems(...args: OperationRequestArgs<"opensea-collection-rarest-items">): Promise<OperationResponseMap["opensea-collection-rarest-items"]>;
  collectionSearchItems(...args: OperationRequestArgs<"opensea-collection-search-items">): Promise<OperationResponseMap["opensea-collection-search-items"]>;
  collectionSocialProof(...args: OperationRequestArgs<"opensea-collection-social-proof">): Promise<OperationResponseMap["opensea-collection-social-proof"]>;
  collectionTopSales(...args: OperationRequestArgs<"opensea-collection-top-sales">): Promise<OperationResponseMap["opensea-collection-top-sales"]>;
  collectionTraitOffers(...args: OperationRequestArgs<"opensea-collection-trait-offers">): Promise<OperationResponseMap["opensea-collection-trait-offers"]>;
  collectionTraits(...args: OperationRequestArgs<"opensea-collection-traits">): Promise<OperationResponseMap["opensea-collection-traits"]>;
  collections(...args: OperationRequestArgs<"opensea-collections">): Promise<OperationResponseMap["opensea-collections"]>;
  drops(...args: OperationRequestArgs<"opensea-drops">): Promise<OperationResponseMap["opensea-drops"]>;
  item(...args: OperationRequestArgs<"opensea-item">): Promise<OperationResponseMap["opensea-item"]>;
  itemActivity(...args: OperationRequestArgs<"opensea-item-activity">): Promise<OperationResponseMap["opensea-item-activity"]>;
  itemChart(...args: OperationRequestArgs<"opensea-item-chart">): Promise<OperationResponseMap["opensea-item-chart"]>;
  itemDepth(...args: OperationRequestArgs<"opensea-item-depth">): Promise<OperationResponseMap["opensea-item-depth"]>;
  itemListings(...args: OperationRequestArgs<"opensea-item-listings">): Promise<OperationResponseMap["opensea-item-listings"]>;
  itemOffers(...args: OperationRequestArgs<"opensea-item-offers">): Promise<OperationResponseMap["opensea-item-offers"]>;
  itemOwners(...args: OperationRequestArgs<"opensea-item-owners">): Promise<OperationResponseMap["opensea-item-owners"]>;
  mostWatched(...args: OperationRequestArgs<"opensea-most-watched">): Promise<OperationResponseMap["opensea-most-watched"]>;
  profile(...args: OperationRequestArgs<"opensea-profile">): Promise<OperationResponseMap["opensea-profile"]>;
  profileActivity(...args: OperationRequestArgs<"opensea-profile-activity">): Promise<OperationResponseMap["opensea-profile-activity"]>;
  profileCollections(...args: OperationRequestArgs<"opensea-profile-collections">): Promise<OperationResponseMap["opensea-profile-collections"]>;
  profileCreated(...args: OperationRequestArgs<"opensea-profile-created">): Promise<OperationResponseMap["opensea-profile-created"]>;
  profileItems(...args: OperationRequestArgs<"opensea-profile-items">): Promise<OperationResponseMap["opensea-profile-items"]>;
  profileSearchItems(...args: OperationRequestArgs<"opensea-profile-search-items">): Promise<OperationResponseMap["opensea-profile-search-items"]>;
  rankings(...args: OperationRequestArgs<"opensea-rankings">): Promise<OperationResponseMap["opensea-rankings"]>;
  searchCollections(...args: OperationRequestArgs<"opensea-search-collections">): Promise<OperationResponseMap["opensea-search-collections"]>;
  topMovers(...args: OperationRequestArgs<"opensea-top-movers">): Promise<OperationResponseMap["opensea-top-movers"]>;
}
export { OpenSeaClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default OpenSeaClient;
