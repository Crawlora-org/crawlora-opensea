# @crawlora-org/opensea — OpenSea API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted OpenSea API.
It exposes 36 API endpoints for NFT collections, items, rankings, listings, offers, and marketplace activity through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-javascript-homepage). It does not run a browser or scrape OpenSea locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by OpenSea or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-javascript-pricing)

## Install

```sh
npm install @crawlora-org/opensea
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=opensea-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { OpenSeaClient } from "@crawlora-org/opensea";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new OpenSeaClient({ apiKey });
const result1 = await client.collection({ slug: "cryptopunks" });
console.log(result1);
const result2 = await client.rankings({ limit: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `OpenSeaClient`. Operation
methods are available directly in camelCase and through the `opensea`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-opensea/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-opensea/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported OpenSea API endpoints

This package exposes each route below as a direct method and through the `opensea` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-opensea/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
