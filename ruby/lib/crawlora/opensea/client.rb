require "json"
require "net/http"
require "uri"

module Crawlora
  module Opensea
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"opensea-activity": {"bodyParam": null, "bodyRequired": false, "id": "opensea-activity", "method": "GET", "params": [{"default": 20, "description": "Events per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated event types", "enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "path": "/opensea/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-categories": {"bodyParam": null, "bodyRequired": false, "id": "opensea-categories", "method": "GET", "params": [], "path": "/opensea/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-chains": {"bodyParam": null, "bodyRequired": false, "id": "opensea-chains", "method": "GET", "params": [], "path": "/opensea/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-activity": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-activity", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Events per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated event types", "enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "path": "/opensea/collection/{slug}/activity", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-best-deals": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-best-deals", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/best-deals", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-chart": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-chart", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": "floor_price", "description": "Series to return", "enum": ["floor_price", "volume"], "in": "query", "name": "metric", "type": "string"}, {"default": "SEVEN_DAYS", "description": "Window", "enum": ["ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"], "in": "query", "name": "timeframe", "type": "string"}], "path": "/opensea/collection/{slug}/chart", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["floor_price", "volume"], "in": "query", "name": "metric", "type": "string"}, {"enum": ["ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"], "in": "query", "name": "timeframe", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-depth": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-depth", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/depth", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-holders": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-holders", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Holders per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DESC", "description": "Sort direction by quantity held", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/collection/{slug}/holders", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-items", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Items per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "PRICE", "description": "Sort field", "enum": ["PRICE", "LAST_SALE_DATE", "RARITY", "CREATED_DATE"], "in": "query", "name": "sort_by", "type": "string"}, {"default": "ASC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}, {"description": "Only return items with a standing listing", "in": "query", "name": "listed_only", "type": "boolean"}, {"description": "Comma-separated trait_type:value pairs", "in": "query", "name": "traits", "type": "string", "x-example": "Fur:Solid Gold,Eyes:Laser Eyes"}, {"description": "Minimum listing price in the collection's native token", "in": "query", "name": "min_price", "type": "number"}, {"description": "Maximum listing price in the collection's native token", "in": "query", "name": "max_price", "type": "number"}, {"description": "Minimum rarity rank (1 is rarest)", "in": "query", "name": "min_rarity", "type": "integer"}, {"description": "Maximum rarity rank", "in": "query", "name": "max_rarity", "type": "integer"}], "path": "/opensea/collection/{slug}/items", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["PRICE", "LAST_SALE_DATE", "RARITY", "CREATED_DATE"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}, {"in": "query", "name": "listed_only", "type": "boolean"}, {"in": "query", "name": "traits", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "min_rarity", "type": "integer"}, {"in": "query", "name": "max_rarity", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-collection-offers": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-offers", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Price levels per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DESC", "description": "Sort direction by offer price", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/collection/{slug}/offers", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-rarest-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-rarest-items", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/rarest-items", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-search-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-search-items", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"description": "Search keyword", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "gold"}, {"default": 20, "description": "Results per page, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/collection/{slug}/search-items", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-collection-social-proof": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-social-proof", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/social-proof", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-top-sales": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-top-sales", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}], "path": "/opensea/collection/{slug}/top-sales", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-collection-trait-offers": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-trait-offers", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Price levels per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DESC", "description": "Sort direction by offer price", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/collection/{slug}/trait-offers", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collection-traits": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collection-traits", "method": "GET", "params": [{"description": "OpenSea collection slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "boredapeyachtclub"}, {"default": 20, "description": "Trait types per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/collection/{slug}/traits", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-collections": {"bodyParam": null, "bodyRequired": false, "id": "opensea-collections", "method": "GET", "params": [{"description": "Comma-separated collection slugs, at most 50", "in": "query", "name": "slugs", "required": true, "type": "string", "x-example": "boredapeyachtclub,azuki"}], "path": "/opensea/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slugs", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-drops": {"bodyParam": null, "bodyRequired": false, "id": "opensea-drops", "method": "GET", "params": [{"default": "UPCOMING", "description": "Calendar window", "enum": ["UPCOMING", "RECENTLY_MINTED"], "in": "query", "name": "type", "type": "string"}, {"default": 20, "description": "Drops per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/drops", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["UPCOMING", "RECENTLY_MINTED"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-item": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-item-activity": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-activity", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}, {"default": 20, "description": "Events per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated event types", "enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/activity", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-item-chart": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-chart", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "2087"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/chart", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-item-depth": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-depth", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/depth", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-item-listings": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-listings", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}, {"default": 20, "description": "Listings per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "ASC", "description": "Sort direction by price", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/listings", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-item-offers": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-offers", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}, {"default": 20, "description": "Offers per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/offers", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-item-owners": {"bodyParam": null, "bodyRequired": false, "id": "opensea-item-owners", "method": "GET", "params": [{"description": "Chain identifier from /opensea/chains", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "NFT contract address", "in": "path", "name": "contract_address", "required": true, "type": "string", "x-example": "0xbc4ca0eda7647a8ab7c2061c2e118a18a936f13d"}, {"description": "Token id within the contract", "in": "path", "name": "token_id", "required": true, "type": "string", "x-example": "1"}, {"default": 20, "description": "Owners per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/item/{chain}/{contract_address}/{token_id}/owners", "pathParams": ["chain", "contract_address", "token_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-most-watched": {"bodyParam": null, "bodyRequired": false, "id": "opensea-most-watched", "method": "GET", "params": [{"default": 20, "description": "Collections to return, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/most-watched", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-profile": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}], "path": "/opensea/profile/{identifier}", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "opensea-profile-activity": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-activity", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}, {"default": 20, "description": "Events per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated event types", "enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "path": "/opensea/profile/{identifier}/activity", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["SALE", "LISTING", "OFFER", "TRANSFER", "MINT", "COLLECTION_OFFER", "TRAIT_OFFER"], "in": "query", "name": "event_types", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-profile-collections": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-collections", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}, {"default": 20, "description": "Collections per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/profile/{identifier}/collections", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-profile-created": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-created", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "0xaba7161a7fb69c88e16ed9f455ce62b791ee4d03"}, {"default": 20, "description": "Collections per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "VOLUME", "description": "Sort field", "enum": ["VOLUME", "ONE_DAY_VOLUME", "FLOOR_PRICE", "SALES"], "in": "query", "name": "sort_by", "type": "string"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/profile/{identifier}/created", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["VOLUME", "ONE_DAY_VOLUME", "FLOOR_PRICE", "SALES"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-profile-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-items", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}, {"default": 20, "description": "Items per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DESC", "description": "Sort direction by received date", "enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "path": "/opensea/profile/{identifier}/items", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort_direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-profile-search-items": {"bodyParam": null, "bodyRequired": false, "id": "opensea-profile-search-items", "method": "GET", "params": [{"description": "Wallet address, ENS name, or OpenSea username", "in": "path", "name": "identifier", "required": true, "type": "string", "x-example": "vitalik.eth"}, {"description": "Search keyword", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "ape"}, {"default": 20, "description": "Results per page, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/profile/{identifier}/search-items", "pathParams": ["identifier"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-rankings": {"bodyParam": null, "bodyRequired": false, "id": "opensea-rankings", "method": "GET", "params": [{"default": "TRENDING", "description": "Ranking board", "enum": ["TOP", "TRENDING", "NEW"], "in": "query", "name": "ranking", "type": "string"}, {"default": "ONE_DAY", "description": "Ranking window", "enum": ["ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"], "in": "query", "name": "timeframe", "type": "string"}, {"default": 20, "description": "Collections per page, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous next_page_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/opensea/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["TOP", "TRENDING", "NEW"], "in": "query", "name": "ranking", "type": "string"}, {"enum": ["ONE_HOUR", "ONE_DAY", "SEVEN_DAYS", "THIRTY_DAYS", "ALL_TIME"], "in": "query", "name": "timeframe", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "opensea-search-collections": {"bodyParam": null, "bodyRequired": false, "id": "opensea-search-collections", "method": "GET", "params": [{"description": "Search keyword", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "ape"}, {"default": 20, "description": "Results per page, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/search/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "opensea-top-movers": {"bodyParam": null, "bodyRequired": false, "id": "opensea-top-movers", "method": "GET", "params": [{"default": 20, "description": "Collections to return, 1-100", "in": "query", "name": "limit", "type": "integer"}], "path": "/opensea/top-movers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["opensea-activity", "opensea-categories", "opensea-chains", "opensea-collection", "opensea-collection-activity", "opensea-collection-best-deals", "opensea-collection-chart", "opensea-collection-depth", "opensea-collection-holders", "opensea-collection-items", "opensea-collection-offers", "opensea-collection-rarest-items", "opensea-collection-search-items", "opensea-collection-social-proof", "opensea-collection-top-sales", "opensea-collection-trait-offers", "opensea-collection-traits", "opensea-collections", "opensea-drops", "opensea-item", "opensea-item-activity", "opensea-item-chart", "opensea-item-depth", "opensea-item-listings", "opensea-item-offers", "opensea-item-owners", "opensea-most-watched", "opensea-profile", "opensea-profile-activity", "opensea-profile-collections", "opensea-profile-created", "opensea-profile-items", "opensea-profile-search-items", "opensea-rankings", "opensea-search-collections", "opensea-top-movers"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-opensea-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-activity', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-categories', params, response_type: response_type)
      end
      define_method('chains') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-chains', params, response_type: response_type)
      end
      define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection', params, response_type: response_type)
      end
      define_method('collection_activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-activity', params, response_type: response_type)
      end
      define_method('collection_best_deals') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-best-deals', params, response_type: response_type)
      end
      define_method('collection_chart') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-chart', params, response_type: response_type)
      end
      define_method('collection_depth') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-depth', params, response_type: response_type)
      end
      define_method('collection_holders') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-holders', params, response_type: response_type)
      end
      define_method('collection_items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-items', params, response_type: response_type)
      end
      define_method('collection_offers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-offers', params, response_type: response_type)
      end
      define_method('collection_rarest_items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-rarest-items', params, response_type: response_type)
      end
      define_method('collection_search_items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-search-items', params, response_type: response_type)
      end
      define_method('collection_social_proof') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-social-proof', params, response_type: response_type)
      end
      define_method('collection_top_sales') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-top-sales', params, response_type: response_type)
      end
      define_method('collection_trait_offers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-trait-offers', params, response_type: response_type)
      end
      define_method('collection_traits') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collection-traits', params, response_type: response_type)
      end
      define_method('collections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-collections', params, response_type: response_type)
      end
      define_method('drops') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-drops', params, response_type: response_type)
      end
      define_method('item') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-item', params, response_type: response_type)
      end
      define_method('item_activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-item-activity', params, response_type: response_type)
      end
      define_method('item_chart') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-item-chart', params, response_type: response_type)
      end
      define_method('item_depth') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-item-depth', params, response_type: response_type)
      end
      define_method('item_listings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-item-listings', params, response_type: response_type)
      end
      define_method('item_offers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-item-offers', params, response_type: response_type)
      end
      define_method('item_owners') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-item-owners', params, response_type: response_type)
      end
      define_method('most_watched') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-most-watched', params, response_type: response_type)
      end
      define_method('profile') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-profile', params, response_type: response_type)
      end
      define_method('profile_activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-profile-activity', params, response_type: response_type)
      end
      define_method('profile_collections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-profile-collections', params, response_type: response_type)
      end
      define_method('profile_created') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-profile-created', params, response_type: response_type)
      end
      define_method('profile_items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-profile-items', params, response_type: response_type)
      end
      define_method('profile_search_items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-profile-search-items', params, response_type: response_type)
      end
      define_method('rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-rankings', params, response_type: response_type)
      end
      define_method('search_collections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-search-collections', params, response_type: response_type)
      end
      define_method('top_movers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('opensea-top-movers', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
