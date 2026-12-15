# OpenSea API endpoint reference and client usage

This reference lists all 36 public OpenSea API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/opensea`, `crawlora-opensea`, and `crawlora-opensea` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape OpenSea locally; Crawlora is independent from and not endorsed by OpenSea or its owners.

The package tracks the public API contract revision `sha256:8602d73557d0087f51093ffd1eee7ac495e75c003cc39877f6ec92f593021225` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `opensea`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `activity` | `activity` | `opensea.activity` | `GET /opensea/activity` | `limit` (query, optional), `cursor` (query, optional), `event_types` (query, optional; values: `SALE`, `LISTING`, `OFFER`, `TRANSFER`, `MINT`, `COLLECTION_OFFER`, `TRAIT_OFFER`) | List marketplace-wide OpenSea activity |
| `categories` | `categories` | `opensea.categories` | `GET /opensea/categories` | — | List OpenSea's browse categories |
| `chains` | `chains` | `opensea.chains` | `GET /opensea/chains` | — | List the chains OpenSea indexes |
| `collection` | `collection` | `opensea.collection` | `GET /opensea/collection/{slug}` | `slug` (path, required) | Get an OpenSea collection |
| `collectionActivity` | `collection_activity` | `opensea.collection_activity` | `GET /opensea/collection/{slug}/activity` | `slug` (path, required), `limit` (query, optional), `cursor` (query, optional), `event_types` (query, optional; values: `SALE`, `LISTING`, `OFFER`, `TRANSFER`, `MINT`, `COLLECTION_OFFER`, `TRAIT_OFFER`) | List an OpenSea collection's marketplace activity |
| `collectionBestDeals` | `collection_best_deals` | `opensea.collection_best_deals` | `GET /opensea/collection/{slug}/best-deals` | `slug` (path, required) | List an OpenSea collection's best-value listings |
| `collectionChart` | `collection_chart` | `opensea.collection_chart` | `GET /opensea/collection/{slug}/chart` | `slug` (path, required), `metric` (query, optional; values: `floor_price`, `volume`), `timeframe` (query, optional; values: `ONE_HOUR`, `ONE_DAY`, `SEVEN_DAYS`, `THIRTY_DAYS`, `ALL_TIME`) | Get an OpenSea collection's price or volume history |
| `collectionDepth` | `collection_depth` | `opensea.collection_depth` | `GET /opensea/collection/{slug}/depth` | `slug` (path, required) | Get an OpenSea collection's order book |
| `collectionHolders` | `collection_holders` | `opensea.collection_holders` | `GET /opensea/collection/{slug}/holders` | `slug` (path, required), `limit` (query, optional), `cursor` (query, optional), `sort_direction` (query, optional; values: `ASC`, `DESC`) | List an OpenSea collection's holders |
| `collectionItems` | `collection_items` | `opensea.collection_items` | `GET /opensea/collection/{slug}/items` | `slug` (path, required), `limit` (query, optional), `cursor` (query, optional), `sort_by` (query, optional; values: `PRICE`, `LAST_SALE_DATE`, `RARITY`, `CREATED_DATE`), `sort_direction` (query, optional; values: `ASC`, `DESC`), `listed_only` (query, optional), `traits` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `min_rarity` (query, optional), `max_rarity` (query, optional) | List items in an OpenSea collection |
| `collectionOffers` | `collection_offers` | `opensea.collection_offers` | `GET /opensea/collection/{slug}/offers` | `slug` (path, required), `limit` (query, optional), `cursor` (query, optional), `sort_direction` (query, optional; values: `ASC`, `DESC`) | List an OpenSea collection's offer book |
| `collectionRarestItems` | `collection_rarest_items` | `opensea.collection_rarest_items` | `GET /opensea/collection/{slug}/rarest-items` | `slug` (path, required) | List an OpenSea collection's rarest listed items |
| `collections` | `collections` | `opensea.collections` | `GET /opensea/collections` | `slugs` (query, required) | Look up several OpenSea collections at once |
| `collectionSearchItems` | `collection_search_items` | `opensea.collection_search_items` | `GET /opensea/collection/{slug}/search-items` | `slug` (path, required), `query` (query, required), `limit` (query, optional) | Search items inside an OpenSea collection |
| `collectionSocialProof` | `collection_social_proof` | `opensea.collection_social_proof` | `GET /opensea/collection/{slug}/social-proof` | `slug` (path, required) | Get an OpenSea collection's social following |
| `collectionTopSales` | `collection_top_sales` | `opensea.collection_top_sales` | `GET /opensea/collection/{slug}/top-sales` | `slug` (path, required) | List an OpenSea collection's highest-value sales |
| `collectionTraitOffers` | `collection_trait_offers` | `opensea.collection_trait_offers` | `GET /opensea/collection/{slug}/trait-offers` | `slug` (path, required), `limit` (query, optional), `cursor` (query, optional), `sort_direction` (query, optional; values: `ASC`, `DESC`) | List an OpenSea collection's trait offer book |
| `collectionTraits` | `collection_traits` | `opensea.collection_traits` | `GET /opensea/collection/{slug}/traits` | `slug` (path, required), `limit` (query, optional), `cursor` (query, optional) | List an OpenSea collection's traits |
| `drops` | `drops` | `opensea.drops` | `GET /opensea/drops` | `type` (query, optional; values: `UPCOMING`, `RECENTLY_MINTED`), `limit` (query, optional), `cursor` (query, optional) | List the OpenSea drop calendar |
| `item` | `item` | `opensea.item` | `GET /opensea/item/{chain}/{contract_address}/{token_id}` | `chain` (path, required), `contract_address` (path, required), `token_id` (path, required) | Get a single OpenSea NFT |
| `itemActivity` | `item_activity` | `opensea.item_activity` | `GET /opensea/item/{chain}/{contract_address}/{token_id}/activity` | `chain` (path, required), `contract_address` (path, required), `token_id` (path, required), `limit` (query, optional), `cursor` (query, optional), `event_types` (query, optional; values: `SALE`, `LISTING`, `OFFER`, `TRANSFER`, `MINT`, `COLLECTION_OFFER`, `TRAIT_OFFER`) | List one OpenSea NFT's event history |
| `itemChart` | `item_chart` | `opensea.item_chart` | `GET /opensea/item/{chain}/{contract_address}/{token_id}/chart` | `chain` (path, required), `contract_address` (path, required), `token_id` (path, required) | Get an OpenSea NFT's sale-price history |
| `itemDepth` | `item_depth` | `opensea.item_depth` | `GET /opensea/item/{chain}/{contract_address}/{token_id}/depth` | `chain` (path, required), `contract_address` (path, required), `token_id` (path, required) | Get an OpenSea NFT's order book |
| `itemListings` | `item_listings` | `opensea.item_listings` | `GET /opensea/item/{chain}/{contract_address}/{token_id}/listings` | `chain` (path, required), `contract_address` (path, required), `token_id` (path, required), `limit` (query, optional), `cursor` (query, optional), `sort_direction` (query, optional; values: `ASC`, `DESC`) | List standing listings for an OpenSea NFT |
| `itemOffers` | `item_offers` | `opensea.item_offers` | `GET /opensea/item/{chain}/{contract_address}/{token_id}/offers` | `chain` (path, required), `contract_address` (path, required), `token_id` (path, required), `limit` (query, optional), `cursor` (query, optional) | List standing offers for an OpenSea NFT |
| `itemOwners` | `item_owners` | `opensea.item_owners` | `GET /opensea/item/{chain}/{contract_address}/{token_id}/owners` | `chain` (path, required), `contract_address` (path, required), `token_id` (path, required), `limit` (query, optional), `cursor` (query, optional) | List the owners of an OpenSea NFT |
| `mostWatched` | `most_watched` | `opensea.most_watched` | `GET /opensea/most-watched` | `limit` (query, optional) | List the most watchlisted OpenSea collections |
| `profile` | `profile` | `opensea.profile` | `GET /opensea/profile/{identifier}` | `identifier` (path, required) | Get a public OpenSea profile |
| `profileActivity` | `profile_activity` | `opensea.profile_activity` | `GET /opensea/profile/{identifier}/activity` | `identifier` (path, required), `limit` (query, optional), `cursor` (query, optional), `event_types` (query, optional; values: `SALE`, `LISTING`, `OFFER`, `TRANSFER`, `MINT`, `COLLECTION_OFFER`, `TRAIT_OFFER`) | List a wallet's NFT marketplace activity |
| `profileCollections` | `profile_collections` | `opensea.profile_collections` | `GET /opensea/profile/{identifier}/collections` | `identifier` (path, required), `limit` (query, optional), `cursor` (query, optional) | List the collections a wallet holds |
| `profileCreated` | `profile_created` | `opensea.profile_created` | `GET /opensea/profile/{identifier}/created` | `identifier` (path, required), `limit` (query, optional), `cursor` (query, optional), `sort_by` (query, optional; values: `VOLUME`, `ONE_DAY_VOLUME`, `FLOOR_PRICE`, `SALES`), `sort_direction` (query, optional; values: `ASC`, `DESC`) | List the collections a wallet created |
| `profileItems` | `profile_items` | `opensea.profile_items` | `GET /opensea/profile/{identifier}/items` | `identifier` (path, required), `limit` (query, optional), `cursor` (query, optional), `sort_direction` (query, optional; values: `ASC`, `DESC`) | List the NFTs a wallet holds |
| `profileSearchItems` | `profile_search_items` | `opensea.profile_search_items` | `GET /opensea/profile/{identifier}/search-items` | `identifier` (path, required), `query` (query, required), `limit` (query, optional) | Search the NFTs a wallet holds |
| `rankings` | `rankings` | `opensea.rankings` | `GET /opensea/rankings` | `ranking` (query, optional; values: `TOP`, `TRENDING`, `NEW`), `timeframe` (query, optional; values: `ONE_HOUR`, `ONE_DAY`, `SEVEN_DAYS`, `THIRTY_DAYS`, `ALL_TIME`), `limit` (query, optional), `cursor` (query, optional) | List ranked OpenSea collections |
| `searchCollections` | `search_collections` | `opensea.search_collections` | `GET /opensea/search/collections` | `query` (query, required), `limit` (query, optional) | Search OpenSea collections by keyword |
| `topMovers` | `top_movers` | `opensea.top_movers` | `GET /opensea/top-movers` | `limit` (query, optional) | List the biggest movers on OpenSea |

## Client forms

- JavaScript: import `OpenSeaClient` (also exported as `Client`) from `@crawlora-org/opensea`; use `new OpenSeaClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `OpenSeaClient` (also exported as `Client`) from `crawlora_opensea`; use `with OpenSeaClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncOpenSeaClient`, used with `async with` and `await`.
- Rust: add `crawlora-opensea` with Cargo; import `Client` and the generated operation parameter struct, then call `client.opensea.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-opensea/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
