<?php

declare(strict_types=1);

namespace Crawlora\Opensea;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'opensea';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 36;
    public const OPERATION_IDS = ["opensea-activity", "opensea-categories", "opensea-chains", "opensea-collection", "opensea-collection-activity", "opensea-collection-best-deals", "opensea-collection-chart", "opensea-collection-depth", "opensea-collection-holders", "opensea-collection-items", "opensea-collection-offers", "opensea-collection-rarest-items", "opensea-collection-search-items", "opensea-collection-social-proof", "opensea-collection-top-sales", "opensea-collection-trait-offers", "opensea-collection-traits", "opensea-collections", "opensea-drops", "opensea-item", "opensea-item-activity", "opensea-item-chart", "opensea-item-depth", "opensea-item-listings", "opensea-item-offers", "opensea-item-owners", "opensea-most-watched", "opensea-profile", "opensea-profile-activity", "opensea-profile-collections", "opensea-profile-created", "opensea-profile-items", "opensea-profile-search-items", "opensea-rankings", "opensea-search-collections", "opensea-top-movers"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"opensea-activity": {"bodyParam": null, "bodyRequired": false, "id": "opensea-activity", "method": "GET", "params": [{"default": 20, "description": "Events per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated event types", "enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "path": "/opensea/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-categories": {"bodyParam": null, "bodyRequired": false, "id": "opensea-categories", "method": "GET", "params": [], "path": "/opensea/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-chains": {"bodyParam": null, "bodyRequired": false, "id": "opensea-chains", "method": "GET", "params": [], "path": "/opensea/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-activity": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-activity", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Events per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated event types", "enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "path": "/opensea/collection/{slug}/activity", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-best-deals": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-best-deals", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/best-deals", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-chart": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-chart", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": "floor_price", "description": "Series to return", "enum": ["floor_price", "volume"], "in": "query", "name": "metric", "type": "string"}, {"default": "SEVEN_DAYS", "description": "Window", "enum": ["ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"], "in": "query", "name": "timeframe", "type": "string"}], "path": "/opensea/collection/{slug}/chart", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["floor_price", "volume"], "in": "query", "name": "metric", "type": "string"}, {"enum": ["ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"], "in": "query", "name": "timeframe", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-depth": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-depth", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/depth", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-holders": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-holders", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Holders per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DESC", "description": "Sort direction by quantity held", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/collection/{slug}/holders", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-items", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Items per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "PRICE", "description": "Sort field", "enum": ["PRICE", "LAST_SALE_DATE", "RARITY", "CREATED_DATE"], "in": "query", "name": "sort_by", "type": "string"}, {"default": "ASC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}, {"description": "Only return items with a standing listing", "in": "query", "name": "listed_only", "type": "boolean"}, {"description": "Comma-separated trait_type:value pairs", "in": "query", "name": "traits", "type": "string", "x-example": "Fur:Solid Gold,Eyes:Laser Eyes"}, {"description": "Minimum listing price in the collection's native token", "in": "query", "name": "min_price", "type": "number"}, {"description": "Maximum listing price in the collection's native token", "in": "query", "name": "max_price", "type": "number"}, {"description": "Minimum rarity rank (1 is rarest)", "in": "query", "name": "min_rarity", "type": "integer"}, {"description": "Maximum rarity rank", "in": "query", "name": "max_rarity", "type": "integer"}], "path": "/opensea/collection/{slug}/items", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["PRICE", "LAST_SALE_DATE", "RARITY", "CREATED_DATE"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}, {"in": "query", "name": "listed_only", "type": "boolean"}, {"in": "query", "name": "traits", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "min_rarity", "type": "integer"}, {"in": "query", "name": "max_rarity", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-collection-offers": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-offers", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Price levels per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DESC", "description": "Sort direction by offer price", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/collection/{slug}/offers", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-rarest-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-rarest-items", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/rarest-items", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-search-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-search-items", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"description": "Search keyword", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "gold"}, {"default": 20, "description": "Results per page, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/collection/{slug}/search-items", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-collection-social-proof": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-social-proof", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/social-proof", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-top-sales": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-top-sales", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/top-sales", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-trait-offers": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-trait-offers", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Price levels per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DESC", "description": "Sort direction by offer price", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/collection/{slug}/trait-offers", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-traits": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-traits", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Trait types per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/collection/{slug}/traits", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collections": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collections", "method": "GET", "params": [{"description": "Comma-separated collection slugs, at most 50", "in": "query", "name": "slugs", "required": true, "type": "string", "x-example": "boredapeyachtclub,azuki"}], "path": "/opensea/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slugs", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-drops": {"bodyParam": null, "bodyRequired": false, "id": "opensea-drops", "method": "GET", "params": [{"default": "UPCOMING", "description": "Calendar window", "enum": ["UPCOMING", "RECENTLY_MINTED"], "in": "query", "name": "type", "type": "string"}, {"default": 20, "description": "Drops per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/drops", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["UPCOMING", "RECENTLY_MINTED"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-item": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-item-activity": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-activity", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}, {"default": 20, "description": "Events per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated event types", "enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/activity", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-item-chart": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-chart", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "2087"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/chart", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-item-depth": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-depth", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/depth", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-item-listings": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-listings", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}, {"default": 20, "description": "Listings per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "ASC", "description": "Sort direction by price", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/listings", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-item-offers": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-offers", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}, {"default": 20, "description": "Offers per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/offers", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-item-owners": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-owners", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}, {"default": 20, "description": "Owners per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/owners", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-most-watched": {"bodyParam": null, "bodyRequired": false, "id": "opensea-most-watched", "method": "GET", "params": [{"default": 20, "description": "Collections to return, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/most-watched", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-profile": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}], "path": "/opensea/profile/{identifier}", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-profile-activity": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-activity", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}, {"default": 20, "description": "Events per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated event types", "enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "path": "/opensea/profile/{identifier}/activity", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-profile-collections": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-collections", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}, {"default": 20, "description": "Collections per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/profile/{identifier}/collections", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-profile-created": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-created", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "0xaba7161a7fb69c88e16ed9f455ce62b791ee4d03"}, {"default": 20, "description": "Collections per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "VOLUME", "description": "Sort field", "enum": ["VOLUME", "ONE_DAY_VOLUME", "FLOOR_PRICE", "SALES"], "in": "query", "name": "sort_by", "type": "string"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/profile/{identifier}/created", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["VOLUME", "ONE_DAY_VOLUME", "FLOOR_PRICE", "SALES"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-profile-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-items", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}, {"default": 20, "description": "Items per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DESC", "description": "Sort direction by received date", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/profile/{identifier}/items", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-profile-search-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-search-items", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}, {"description": "Search keyword", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "ape"}, {"default": 20, "description": "Results per page, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/profile/{identifier}/search-items", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-rankings": {"bodyParam": null, "bodyRequired": false, "id": "opensea-rankings", "method": "GET", "params": [{"default": "TRENDING", "description": "Ranking board", "enum": ["TOP", "TRENDING", "NEW"], "in": "query", "name": "ranking", "type": "string"}, {"default": "ONE_DAY", "description": "Ranking window", "enum": ["ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"], "in": "query", "name": "timeframe", "type": "string"}, {"default": 20, "description": "Collections per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["TOP", "TRENDING", "NEW"], "in": "query", "name": "ranking", "type": "string"}, {"enum": ["ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"], "in": "query", "name": "timeframe", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-search-collections": {"bodyParam": null, "bodyRequired": false, "id": "opensea-search-collections", "method": "GET", "params": [{"description": "Search keyword", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "ape"}, {"default": 20, "description": "Results per page, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/search/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-top-movers": {"bodyParam": null, "bodyRequired": false, "id": "opensea-top-movers", "method": "GET", "params": [{"default": 20, "description": "Collections to return, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/top-movers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-opensea-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-activity", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-categories", $params, $responseType);
    }
    public function chains(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-chains", $params, $responseType);
    }
    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection", $params, $responseType);
    }
    public function collection_activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-activity", $params, $responseType);
    }
    public function collection_best_deals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-best-deals", $params, $responseType);
    }
    public function collection_chart(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-chart", $params, $responseType);
    }
    public function collection_depth(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-depth", $params, $responseType);
    }
    public function collection_holders(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-holders", $params, $responseType);
    }
    public function collection_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-items", $params, $responseType);
    }
    public function collection_offers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-offers", $params, $responseType);
    }
    public function collection_rarest_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-rarest-items", $params, $responseType);
    }
    public function collection_search_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-search-items", $params, $responseType);
    }
    public function collection_social_proof(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-social-proof", $params, $responseType);
    }
    public function collection_top_sales(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-top-sales", $params, $responseType);
    }
    public function collection_trait_offers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-trait-offers", $params, $responseType);
    }
    public function collection_traits(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collection-traits", $params, $responseType);
    }
    public function collections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-collections", $params, $responseType);
    }
    public function drops(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-drops", $params, $responseType);
    }
    public function item(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-item", $params, $responseType);
    }
    public function item_activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-item-activity", $params, $responseType);
    }
    public function item_chart(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-item-chart", $params, $responseType);
    }
    public function item_depth(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-item-depth", $params, $responseType);
    }
    public function item_listings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-item-listings", $params, $responseType);
    }
    public function item_offers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-item-offers", $params, $responseType);
    }
    public function item_owners(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-item-owners", $params, $responseType);
    }
    public function most_watched(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-most-watched", $params, $responseType);
    }
    public function profile(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-profile", $params, $responseType);
    }
    public function profile_activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-profile-activity", $params, $responseType);
    }
    public function profile_collections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-profile-collections", $params, $responseType);
    }
    public function profile_created(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-profile-created", $params, $responseType);
    }
    public function profile_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-profile-items", $params, $responseType);
    }
    public function profile_search_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-profile-search-items", $params, $responseType);
    }
    public function rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-rankings", $params, $responseType);
    }
    public function search_collections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-search-collections", $params, $responseType);
    }
    public function top_movers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("opensea-top-movers", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
