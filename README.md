# OpenSea clients for Crawlora

Official Crawlora client packages for the hosted OpenSea API. Access 36 API endpoints covering NFT collections, items, rankings, listings, offers, and marketplace activity from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape OpenSea locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by OpenSea or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/opensea`](javascript/README.md)
- Python: [`crawlora-opensea`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-opensea`](go.mod)
- Ruby: [`crawlora-opensea`](ruby/README.md)
- Java: [`net.crawlora:crawlora-opensea:0.1.0`](java/README.md)
- PHP: [`crawlora/opensea`](php/README.md)
- Rust: [`crawlora-opensea`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 36 selected public OpenSea API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/opensea/activity` | `opensea-activity` | List marketplace-wide OpenSea activity |
| `GET` | `/opensea/categories` | `opensea-categories` | List OpenSea's browse categories |
| `GET` | `/opensea/chains` | `opensea-chains` | List the chains OpenSea indexes |
| `GET` | `/opensea/collection/{slug}` | `opensea-collection` | Get an OpenSea collection |
| `GET` | `/opensea/collection/{slug}/activity` | `opensea-collection-activity` | List an OpenSea collection's marketplace activity |
| `GET` | `/opensea/collection/{slug}/best-deals` | `opensea-collection-best-deals` | List an OpenSea collection's best-value listings |
| `GET` | `/opensea/collection/{slug}/chart` | `opensea-collection-chart` | Get an OpenSea collection's price or volume history |
| `GET` | `/opensea/collection/{slug}/depth` | `opensea-collection-depth` | Get an OpenSea collection's order book |
| `GET` | `/opensea/collection/{slug}/holders` | `opensea-collection-holders` | List an OpenSea collection's holders |
| `GET` | `/opensea/collection/{slug}/items` | `opensea-collection-items` | List items in an OpenSea collection |
| `GET` | `/opensea/collection/{slug}/offers` | `opensea-collection-offers` | List an OpenSea collection's offer book |
| `GET` | `/opensea/collection/{slug}/rarest-items` | `opensea-collection-rarest-items` | List an OpenSea collection's rarest listed items |
| `GET` | `/opensea/collection/{slug}/search-items` | `opensea-collection-search-items` | Search items inside an OpenSea collection |
| `GET` | `/opensea/collection/{slug}/social-proof` | `opensea-collection-social-proof` | Get an OpenSea collection's social following |
| `GET` | `/opensea/collection/{slug}/top-sales` | `opensea-collection-top-sales` | List an OpenSea collection's highest-value sales |
| `GET` | `/opensea/collection/{slug}/trait-offers` | `opensea-collection-trait-offers` | List an OpenSea collection's trait offer book |
| `GET` | `/opensea/collection/{slug}/traits` | `opensea-collection-traits` | List an OpenSea collection's traits |
| `GET` | `/opensea/collections` | `opensea-collections` | Look up several OpenSea collections at once |
| `GET` | `/opensea/drops` | `opensea-drops` | List the OpenSea drop calendar |
| `GET` | `/opensea/item/{chain}/{contract_address}/{token_id}` | `opensea-item` | Get a single OpenSea NFT |
| `GET` | `/opensea/item/{chain}/{contract_address}/{token_id}/activity` | `opensea-item-activity` | List one OpenSea NFT's event history |
| `GET` | `/opensea/item/{chain}/{contract_address}/{token_id}/chart` | `opensea-item-chart` | Get an OpenSea NFT's sale-price history |
| `GET` | `/opensea/item/{chain}/{contract_address}/{token_id}/depth` | `opensea-item-depth` | Get an OpenSea NFT's order book |
| `GET` | `/opensea/item/{chain}/{contract_address}/{token_id}/listings` | `opensea-item-listings` | List standing listings for an OpenSea NFT |
| `GET` | `/opensea/item/{chain}/{contract_address}/{token_id}/offers` | `opensea-item-offers` | List standing offers for an OpenSea NFT |
| `GET` | `/opensea/item/{chain}/{contract_address}/{token_id}/owners` | `opensea-item-owners` | List the owners of an OpenSea NFT |
| `GET` | `/opensea/most-watched` | `opensea-most-watched` | List the most watchlisted OpenSea collections |
| `GET` | `/opensea/profile/{identifier}` | `opensea-profile` | Get a public OpenSea profile |
| `GET` | `/opensea/profile/{identifier}/activity` | `opensea-profile-activity` | List a wallet's NFT marketplace activity |
| `GET` | `/opensea/profile/{identifier}/collections` | `opensea-profile-collections` | List the collections a wallet holds |
| `GET` | `/opensea/profile/{identifier}/created` | `opensea-profile-created` | List the collections a wallet created |
| `GET` | `/opensea/profile/{identifier}/items` | `opensea-profile-items` | List the NFTs a wallet holds |
| `GET` | `/opensea/profile/{identifier}/search-items` | `opensea-profile-search-items` | Search the NFTs a wallet holds |
| `GET` | `/opensea/rankings` | `opensea-rankings` | List ranked OpenSea collections |
| `GET` | `/opensea/search/collections` | `opensea-search-collections` | Search OpenSea collections by keyword |
| `GET` | `/opensea/top-movers` | `opensea-top-movers` | List the biggest movers on OpenSea |

## License

MIT. See [LICENSE](LICENSE).
