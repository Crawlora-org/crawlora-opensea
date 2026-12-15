# Crawlora OpenSea API client for PHP (`crawlora/opensea`)

This PHP package calls Crawlora's hosted OpenSea API at `https://api.crawlora.net/api/v1`. It exposes 36 endpoints covering NFT collections, items, rankings, listings, offers, and marketplace activity. It does not call or scrape OpenSea directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-php-pricing)

## Install

```sh
composer require crawlora/opensea
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Opensea\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("opensea-collection", ['slug' => 'cryptopunks']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 36 API operations.

## Supported OpenSea API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-opensea/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-opensea). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-opensea/blob/main/docs/usage.md).
