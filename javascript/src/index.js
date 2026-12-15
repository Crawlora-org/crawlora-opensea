import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class OpenSeaClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-opensea-js/0.1.0" });
    this["activity"] = (...args) => this.request("opensea-activity", ...args);
    this["categories"] = (...args) => this.request("opensea-categories", ...args);
    this["chains"] = (...args) => this.request("opensea-chains", ...args);
    this["collection"] = (...args) => this.request("opensea-collection", ...args);
    this["collectionActivity"] = (...args) => this.request("opensea-collection-activity", ...args);
    this["collectionBestDeals"] = (...args) => this.request("opensea-collection-best-deals", ...args);
    this["collectionChart"] = (...args) => this.request("opensea-collection-chart", ...args);
    this["collectionDepth"] = (...args) => this.request("opensea-collection-depth", ...args);
    this["collectionHolders"] = (...args) => this.request("opensea-collection-holders", ...args);
    this["collectionItems"] = (...args) => this.request("opensea-collection-items", ...args);
    this["collectionOffers"] = (...args) => this.request("opensea-collection-offers", ...args);
    this["collectionRarestItems"] = (...args) => this.request("opensea-collection-rarest-items", ...args);
    this["collectionSearchItems"] = (...args) => this.request("opensea-collection-search-items", ...args);
    this["collectionSocialProof"] = (...args) => this.request("opensea-collection-social-proof", ...args);
    this["collectionTopSales"] = (...args) => this.request("opensea-collection-top-sales", ...args);
    this["collectionTraitOffers"] = (...args) => this.request("opensea-collection-trait-offers", ...args);
    this["collectionTraits"] = (...args) => this.request("opensea-collection-traits", ...args);
    this["collections"] = (...args) => this.request("opensea-collections", ...args);
    this["drops"] = (...args) => this.request("opensea-drops", ...args);
    this["item"] = (...args) => this.request("opensea-item", ...args);
    this["itemActivity"] = (...args) => this.request("opensea-item-activity", ...args);
    this["itemChart"] = (...args) => this.request("opensea-item-chart", ...args);
    this["itemDepth"] = (...args) => this.request("opensea-item-depth", ...args);
    this["itemListings"] = (...args) => this.request("opensea-item-listings", ...args);
    this["itemOffers"] = (...args) => this.request("opensea-item-offers", ...args);
    this["itemOwners"] = (...args) => this.request("opensea-item-owners", ...args);
    this["mostWatched"] = (...args) => this.request("opensea-most-watched", ...args);
    this["profile"] = (...args) => this.request("opensea-profile", ...args);
    this["profileActivity"] = (...args) => this.request("opensea-profile-activity", ...args);
    this["profileCollections"] = (...args) => this.request("opensea-profile-collections", ...args);
    this["profileCreated"] = (...args) => this.request("opensea-profile-created", ...args);
    this["profileItems"] = (...args) => this.request("opensea-profile-items", ...args);
    this["profileSearchItems"] = (...args) => this.request("opensea-profile-search-items", ...args);
    this["rankings"] = (...args) => this.request("opensea-rankings", ...args);
    this["searchCollections"] = (...args) => this.request("opensea-search-collections", ...args);
    this["topMovers"] = (...args) => this.request("opensea-top-movers", ...args);
  }
}

export { OpenSeaClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default OpenSeaClient;
