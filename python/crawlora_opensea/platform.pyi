from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelOpenseaCollectionShelfResponseDoc = TypedDict('ModelOpenseaCollectionShelfResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionShelfResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionShelfResponse = TypedDict('ModelOpenseaCollectionShelfResponse', {
    'collections': NotRequired[list[ModelOpenseaCollectionSummary]],
    'next_page_cursor': NotRequired[str],
    'shelf': NotRequired[str],
}, total=False)

ModelOpenseaCollectionSummary = TypedDict('ModelOpenseaCollectionSummary', {
    'category': NotRequired[str],
    'chain': NotRequired[str],
    'contract_address': NotRequired[str],
    'floor_price': NotRequired[ModelOpenseaPrice],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'is_verified': NotRequired[bool],
    'markets': NotRequired[list[ModelOpenseaMarketListing]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'stats': NotRequired[ModelOpenseaCollectionStats],
}, total=False)

ModelOpenseaCollectionStats = TypedDict('ModelOpenseaCollectionStats', {
    'listed_item_count': NotRequired[int],
    'one_day': NotRequired[ModelOpenseaWindowStats],
    'one_hour': NotRequired[ModelOpenseaWindowStats],
    'sales': NotRequired[int],
    'seven_days': NotRequired[ModelOpenseaWindowStats],
    'thirty_days': NotRequired[ModelOpenseaWindowStats],
    'total_supply': NotRequired[int],
    'unique_item_count': NotRequired[int],
    'volume_currency': NotRequired[str],
    'volume_native': NotRequired[float],
    'volume_usd': NotRequired[float],
}, total=False)

ModelOpenseaWindowStats = TypedDict('ModelOpenseaWindowStats', {
    'floor_price_change': NotRequired[float],
    'sales': NotRequired[int],
    'volume_native': NotRequired[float],
    'volume_usd': NotRequired[float],
}, total=False)

ModelOpenseaMarketListing = TypedDict('ModelOpenseaMarketListing', {
    'listed_item_count': NotRequired[int],
    'marketplace': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelOpenseaPrice = TypedDict('ModelOpenseaPrice', {
    'amount': NotRequired[float],
    'chain': NotRequired[str],
    'contract_address': NotRequired[str],
    'currency': NotRequired[str],
    'usd': NotRequired[float],
}, total=False)

ModelOpenseaCollectionSearchResponseDoc = TypedDict('ModelOpenseaCollectionSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionSearchResponse = TypedDict('ModelOpenseaCollectionSearchResponse', {
    'collections': NotRequired[list[ModelOpenseaCollectionSummary]],
    'query': NotRequired[str],
}, total=False)

ModelOpenseaRankingsResponseDoc = TypedDict('ModelOpenseaRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaRankingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaRankingsResponse = TypedDict('ModelOpenseaRankingsResponse', {
    'collections': NotRequired[list[ModelOpenseaRankedCollection]],
    'next_page_cursor': NotRequired[str],
    'ranking': NotRequired[str],
    'timeframe': NotRequired[str],
}, total=False)

ModelOpenseaRankedCollection = TypedDict('ModelOpenseaRankedCollection', {
    'collection': NotRequired[ModelOpenseaCollectionSummary],
    'score': NotRequired[str],
}, total=False)

ModelOpenseaItemSearchResponseDoc = TypedDict('ModelOpenseaItemSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaItemSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaItemSearchResponse = TypedDict('ModelOpenseaItemSearchResponse', {
    'items': NotRequired[list[ModelOpenseaItem]],
    'query': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelOpenseaItem = TypedDict('ModelOpenseaItem', {
    'best_listing': NotRequired[ModelOpenseaPrice],
    'best_offer': NotRequired[ModelOpenseaPrice],
    'chain': NotRequired[str],
    'collection_name': NotRequired[str],
    'collection_slug': NotRequired[str],
    'contract_address': NotRequired[str],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'is_fungible': NotRequired[bool],
    'last_sale': NotRequired[ModelOpenseaPrice],
    'last_sale_at': NotRequired[str],
    'marketplace': NotRequired[str],
    'name': NotRequired[str],
    'owner': NotRequired[ModelOpenseaAccount],
    'rarity_rank': NotRequired[int],
    'token_id': NotRequired[str],
    'traits': NotRequired[list[ModelOpenseaTrait]],
}, total=False)

ModelOpenseaTrait = TypedDict('ModelOpenseaTrait', {
    'trait_type': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelOpenseaAccount = TypedDict('ModelOpenseaAccount', {
    'address': NotRequired[str],
    'display_name': NotRequired[str],
    'image_url': NotRequired[str],
}, total=False)

ModelOpenseaProfileItemsResponseDoc = TypedDict('ModelOpenseaProfileItemsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaProfileItemsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaProfileItemsResponse = TypedDict('ModelOpenseaProfileItemsResponse', {
    'address': NotRequired[str],
    'items': NotRequired[list[ModelOpenseaItem]],
    'next_page_cursor': NotRequired[str],
    'total_items': NotRequired[int],
}, total=False)

ModelOpenseaProfileCollectionsResponseDoc = TypedDict('ModelOpenseaProfileCollectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaProfileCollectionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaProfileCollectionsResponse = TypedDict('ModelOpenseaProfileCollectionsResponse', {
    'address': NotRequired[str],
    'collections': NotRequired[list[ModelOpenseaProfileCollection]],
    'next_page_cursor': NotRequired[str],
}, total=False)

ModelOpenseaProfileCollection = TypedDict('ModelOpenseaProfileCollection', {
    'collection': NotRequired[ModelOpenseaCollectionSummary],
    'item_count': NotRequired[int],
    'total_quantity': NotRequired[int],
}, total=False)

ModelOpenseaActivityResponseDoc = TypedDict('ModelOpenseaActivityResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaActivityResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaActivityResponse = TypedDict('ModelOpenseaActivityResponse', {
    'events': NotRequired[list[ModelOpenseaActivityEvent]],
    'next_page_cursor': NotRequired[str],
    'slug': NotRequired[str],
    'token_id': NotRequired[str],
}, total=False)

ModelOpenseaActivityEvent = TypedDict('ModelOpenseaActivityEvent', {
    'chain': NotRequired[str],
    'collection_name': NotRequired[str],
    'collection_slug': NotRequired[str],
    'contract_address': NotRequired[str],
    'event_time': NotRequired[str],
    'from': NotRequired[ModelOpenseaAccount],
    'id': NotRequired[str],
    'item_image_url': NotRequired[str],
    'item_name': NotRequired[str],
    'marketplace': NotRequired[str],
    'price': NotRequired[ModelOpenseaPrice],
    'quantity': NotRequired[str],
    'sale_type': NotRequired[str],
    'to': NotRequired[ModelOpenseaAccount],
    'token_id': NotRequired[str],
    'transaction_hash': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelOpenseaProfileResponseDoc = TypedDict('ModelOpenseaProfileResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaProfile],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaProfile = TypedDict('ModelOpenseaProfile', {
    'address': NotRequired[str],
    'banner_image_url': NotRequired[str],
    'display_name': NotRequired[str],
    'external_url': NotRequired[str],
    'image_url': NotRequired[str],
    'is_verified': NotRequired[bool],
    'kind': NotRequired[str],
    'twitter_username': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelOpenseaItemOwnersResponseDoc = TypedDict('ModelOpenseaItemOwnersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaItemOwnersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaItemOwnersResponse = TypedDict('ModelOpenseaItemOwnersResponse', {
    'chain': NotRequired[str],
    'contract_address': NotRequired[str],
    'has_more': NotRequired[bool],
    'next_page_cursor': NotRequired[str],
    'owners': NotRequired[list[ModelOpenseaItemOwner]],
    'token_id': NotRequired[str],
    'total_owners': NotRequired[int],
}, total=False)

ModelOpenseaItemOwner = TypedDict('ModelOpenseaItemOwner', {
    'account': NotRequired[ModelOpenseaAccount],
    'quantity': NotRequired[str],
}, total=False)

ModelOpenseaItemOrdersResponseDoc = TypedDict('ModelOpenseaItemOrdersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaItemOrdersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaItemOrdersResponse = TypedDict('ModelOpenseaItemOrdersResponse', {
    'chain': NotRequired[str],
    'contract_address': NotRequired[str],
    'next_page_cursor': NotRequired[str],
    'orders': NotRequired[list[ModelOpenseaOrder]],
    'token_id': NotRequired[str],
}, total=False)

ModelOpenseaOrder = TypedDict('ModelOpenseaOrder', {
    'end_time': NotRequired[str],
    'id': NotRequired[str],
    'maker': NotRequired[ModelOpenseaAccount],
    'marketplace': NotRequired[str],
    'price': NotRequired[ModelOpenseaPrice],
    'quantity': NotRequired[str],
    'start_time': NotRequired[str],
}, total=False)

ModelOpenseaDepthResponseDoc = TypedDict('ModelOpenseaDepthResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaDepthResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaDepthResponse = TypedDict('ModelOpenseaDepthResponse', {
    'chain': NotRequired[str],
    'contract_address': NotRequired[str],
    'listings': NotRequired[list[ModelOpenseaDepthLevel]],
    'offers': NotRequired[list[ModelOpenseaDepthLevel]],
    'slug': NotRequired[str],
    'token_id': NotRequired[str],
}, total=False)

ModelOpenseaDepthLevel = TypedDict('ModelOpenseaDepthLevel', {
    'price': NotRequired[ModelOpenseaPrice],
    'quantity': NotRequired[int],
}, total=False)

ModelOpenseaChartResponseDoc = TypedDict('ModelOpenseaChartResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaChartResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaChartResponse = TypedDict('ModelOpenseaChartResponse', {
    'metric': NotRequired[str],
    'points': NotRequired[list[ModelOpenseaChartPoint]],
    'slug': NotRequired[str],
    'timeframe': NotRequired[str],
}, total=False)

ModelOpenseaChartPoint = TypedDict('ModelOpenseaChartPoint', {
    'currency': NotRequired[str],
    'time': NotRequired[str],
    'usd': NotRequired[float],
    'value': NotRequired[float],
}, total=False)

ModelOpenseaItemResponseDoc = TypedDict('ModelOpenseaItemResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaItem],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaDropsResponseDoc = TypedDict('ModelOpenseaDropsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaDropsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaDropsResponse = TypedDict('ModelOpenseaDropsResponse', {
    'drops': NotRequired[list[ModelOpenseaDrop]],
    'next_page_cursor': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelOpenseaDrop = TypedDict('ModelOpenseaDrop', {
    'chain': NotRequired[str],
    'collection': NotRequired[ModelOpenseaCollectionSummary],
    'contract_address': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelOpenseaCollectionsResponseDoc = TypedDict('ModelOpenseaCollectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionsResponse = TypedDict('ModelOpenseaCollectionsResponse', {
    'collections': NotRequired[list[ModelOpenseaCollectionSummary]],
}, total=False)

ModelOpenseaCollectionTraitsResponseDoc = TypedDict('ModelOpenseaCollectionTraitsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionTraitsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionTraitsResponse = TypedDict('ModelOpenseaCollectionTraitsResponse', {
    'next_page_cursor': NotRequired[str],
    'slug': NotRequired[str],
    'traits': NotRequired[list[ModelOpenseaCollectionTrait]],
}, total=False)

ModelOpenseaCollectionTrait = TypedDict('ModelOpenseaCollectionTrait', {
    'comparison_operator': NotRequired[str],
    'trait_type': NotRequired[str],
    'values': NotRequired[list[ModelOpenseaTraitValue]],
}, total=False)

ModelOpenseaTraitValue = TypedDict('ModelOpenseaTraitValue', {
    'count': NotRequired[int],
    'value': NotRequired[str],
}, total=False)

ModelOpenseaCollectionTraitOffersResponseDoc = TypedDict('ModelOpenseaCollectionTraitOffersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionTraitOffersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionTraitOffersResponse = TypedDict('ModelOpenseaCollectionTraitOffersResponse', {
    'next_page_cursor': NotRequired[str],
    'offers': NotRequired[list[ModelOpenseaTraitOfferAggregate]],
    'slug': NotRequired[str],
    'total_currency': NotRequired[str],
    'total_offers': NotRequired[int],
    'total_value_token': NotRequired[float],
    'total_value_usd': NotRequired[float],
}, total=False)

ModelOpenseaTraitOfferAggregate = TypedDict('ModelOpenseaTraitOfferAggregate', {
    'id': NotRequired[str],
    'price': NotRequired[ModelOpenseaPrice],
    'total_offers': NotRequired[int],
    'trait_type': NotRequired[str],
    'trait_value': NotRequired[str],
}, total=False)

ModelOpenseaCollectionTopSalesResponseDoc = TypedDict('ModelOpenseaCollectionTopSalesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionTopSalesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionTopSalesResponse = TypedDict('ModelOpenseaCollectionTopSalesResponse', {
    'sales': NotRequired[list[ModelOpenseaActivityEvent]],
    'slug': NotRequired[str],
}, total=False)

ModelOpenseaSocialProofResponseDoc = TypedDict('ModelOpenseaSocialProofResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaSocialProofResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaSocialProofResponse = TypedDict('ModelOpenseaSocialProofResponse', {
    'notable_collectors': NotRequired[list[ModelOpenseaAccount]],
    'slug': NotRequired[str],
    'social_count': NotRequired[int],
}, total=False)

ModelOpenseaItemsShelfResponseDoc = TypedDict('ModelOpenseaItemsShelfResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionItemsShelfResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionItemsShelfResponse = TypedDict('ModelOpenseaCollectionItemsShelfResponse', {
    'items': NotRequired[list[ModelOpenseaItem]],
    'shelf': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelOpenseaCollectionOffersResponseDoc = TypedDict('ModelOpenseaCollectionOffersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionOffersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionOffersResponse = TypedDict('ModelOpenseaCollectionOffersResponse', {
    'next_page_cursor': NotRequired[str],
    'offers': NotRequired[list[ModelOpenseaOfferAggregate]],
    'slug': NotRequired[str],
    'total_currency': NotRequired[str],
    'total_offers': NotRequired[int],
    'total_value_token': NotRequired[float],
    'total_value_usd': NotRequired[float],
}, total=False)

ModelOpenseaOfferAggregate = TypedDict('ModelOpenseaOfferAggregate', {
    'id': NotRequired[str],
    'price': NotRequired[ModelOpenseaPrice],
    'total_offers': NotRequired[int],
}, total=False)

ModelOpenseaCollectionItemsResponseDoc = TypedDict('ModelOpenseaCollectionItemsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionItemsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionItemsResponse = TypedDict('ModelOpenseaCollectionItemsResponse', {
    'items': NotRequired[list[ModelOpenseaItem]],
    'next_page_cursor': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelOpenseaCollectionHoldersResponseDoc = TypedDict('ModelOpenseaCollectionHoldersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollectionHoldersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollectionHoldersResponse = TypedDict('ModelOpenseaCollectionHoldersResponse', {
    'holders': NotRequired[list[ModelOpenseaHolder]],
    'next_page_cursor': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelOpenseaHolder = TypedDict('ModelOpenseaHolder', {
    'account': NotRequired[ModelOpenseaAccount],
    'quantity': NotRequired[int],
}, total=False)

ModelOpenseaCollectionResponseDoc = TypedDict('ModelOpenseaCollectionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCollection],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCollection = TypedDict('ModelOpenseaCollection', {
    'banner_image_url': NotRequired[str],
    'category': NotRequired[str],
    'chain': NotRequired[str],
    'contract_address': NotRequired[str],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'discord_url': NotRequired[str],
    'external_url': NotRequired[str],
    'floor_price': NotRequired[ModelOpenseaPrice],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'instagram_username': NotRequired[str],
    'is_verified': NotRequired[bool],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'stats': NotRequired[ModelOpenseaCollectionStats],
    'top_offer': NotRequired[ModelOpenseaPrice],
    'twitter_username': NotRequired[str],
}, total=False)

ModelOpenseaChainsResponseDoc = TypedDict('ModelOpenseaChainsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaChainsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaChainsResponse = TypedDict('ModelOpenseaChainsResponse', {
    'chains': NotRequired[list[ModelOpenseaChain]],
}, total=False)

ModelOpenseaChain = TypedDict('ModelOpenseaChain', {
    'arch': NotRequired[str],
    'identifier': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelOpenseaCategoriesResponseDoc = TypedDict('ModelOpenseaCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelOpenseaCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelOpenseaCategoriesResponse = TypedDict('ModelOpenseaCategoriesResponse', {
    'categories': NotRequired[list[ModelOpenseaCategory]],
}, total=False)

ModelOpenseaCategory = TypedDict('ModelOpenseaCategory', {
    'children': NotRequired[list[ModelOpenseaCategoryChild]],
    'slug': NotRequired[str],
}, total=False)

ModelOpenseaCategoryChild = TypedDict('ModelOpenseaCategoryChild', {
    'display_name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

OpenseaActivityResponse = ModelOpenseaActivityResponseDoc
OpenseaActivityParams = TypedDict('OpenseaActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaCategoriesResponse = ModelOpenseaCategoriesResponseDoc
OpenseaCategoriesParams = TypedDict('OpenseaCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

OpenseaChainsResponse = ModelOpenseaChainsResponseDoc
OpenseaChainsParams = TypedDict('OpenseaChainsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

OpenseaCollectionResponse = ModelOpenseaCollectionResponseDoc
OpenseaCollectionParams = TypedDict('OpenseaCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionActivityResponse = ModelOpenseaActivityResponseDoc
OpenseaCollectionActivityParams = TypedDict('OpenseaCollectionActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaCollectionBestDealsResponse = ModelOpenseaItemsShelfResponseDoc
OpenseaCollectionBestDealsParams = TypedDict('OpenseaCollectionBestDealsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionChartResponse = ModelOpenseaChartResponseDoc
OpenseaCollectionChartParams = TypedDict('OpenseaCollectionChartParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'metric': NotRequired[Literal['floor_price', 'volume']],
    'timeframe': NotRequired[Literal['ONE_HOUR', 'ONE_DAY', 'SEVEN_DAYS', 'THIRTY_DAYS', 'ALL_TIME']],
}, total=False)

OpenseaCollectionDepthResponse = ModelOpenseaDepthResponseDoc
OpenseaCollectionDepthParams = TypedDict('OpenseaCollectionDepthParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionHoldersResponse = ModelOpenseaCollectionHoldersResponseDoc
OpenseaCollectionHoldersParams = TypedDict('OpenseaCollectionHoldersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionItemsResponse = ModelOpenseaCollectionItemsResponseDoc
OpenseaCollectionItemsParams = TypedDict('OpenseaCollectionItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_by': NotRequired[Literal['PRICE', 'LAST_SALE_DATE', 'RARITY', 'CREATED_DATE']],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
    'listed_only': NotRequired[bool],
    'traits': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_rarity': NotRequired[int],
    'max_rarity': NotRequired[int],
}, total=False)

OpenseaCollectionOffersResponse = ModelOpenseaCollectionOffersResponseDoc
OpenseaCollectionOffersParams = TypedDict('OpenseaCollectionOffersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionRarestItemsResponse = ModelOpenseaItemsShelfResponseDoc
OpenseaCollectionRarestItemsParams = TypedDict('OpenseaCollectionRarestItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionSearchItemsResponse = ModelOpenseaItemSearchResponseDoc
OpenseaCollectionSearchItemsParams = TypedDict('OpenseaCollectionSearchItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaCollectionSocialProofResponse = ModelOpenseaSocialProofResponseDoc
OpenseaCollectionSocialProofParams = TypedDict('OpenseaCollectionSocialProofParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionTopSalesResponse = ModelOpenseaCollectionTopSalesResponseDoc
OpenseaCollectionTopSalesParams = TypedDict('OpenseaCollectionTopSalesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionTraitOffersResponse = ModelOpenseaCollectionTraitOffersResponseDoc
OpenseaCollectionTraitOffersParams = TypedDict('OpenseaCollectionTraitOffersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionTraitsResponse = ModelOpenseaCollectionTraitsResponseDoc
OpenseaCollectionTraitsParams = TypedDict('OpenseaCollectionTraitsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaCollectionsResponse = ModelOpenseaCollectionsResponseDoc
OpenseaCollectionsParams = TypedDict('OpenseaCollectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slugs': Required[str],
}, total=False)

OpenseaDropsResponse = ModelOpenseaDropsResponseDoc
OpenseaDropsParams = TypedDict('OpenseaDropsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['UPCOMING', 'RECENTLY_MINTED']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaItemResponse = ModelOpenseaItemResponseDoc
OpenseaItemParams = TypedDict('OpenseaItemParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemActivityResponse = ModelOpenseaActivityResponseDoc
OpenseaItemActivityParams = TypedDict('OpenseaItemActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaItemChartResponse = ModelOpenseaChartResponseDoc
OpenseaItemChartParams = TypedDict('OpenseaItemChartParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemDepthResponse = ModelOpenseaDepthResponseDoc
OpenseaItemDepthParams = TypedDict('OpenseaItemDepthParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemListingsResponse = ModelOpenseaItemOrdersResponseDoc
OpenseaItemListingsParams = TypedDict('OpenseaItemListingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaItemOffersResponse = ModelOpenseaItemOrdersResponseDoc
OpenseaItemOffersParams = TypedDict('OpenseaItemOffersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaItemOwnersResponse = ModelOpenseaItemOwnersResponseDoc
OpenseaItemOwnersParams = TypedDict('OpenseaItemOwnersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaMostWatchedResponse = ModelOpenseaCollectionShelfResponseDoc
OpenseaMostWatchedParams = TypedDict('OpenseaMostWatchedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

OpenseaProfileResponse = ModelOpenseaProfileResponseDoc
OpenseaProfileParams = TypedDict('OpenseaProfileParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'identifier': Required[str],
}, total=False)

OpenseaProfileActivityResponse = ModelOpenseaActivityResponseDoc
OpenseaProfileActivityParams = TypedDict('OpenseaProfileActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaProfileCollectionsResponse = ModelOpenseaProfileCollectionsResponseDoc
OpenseaProfileCollectionsParams = TypedDict('OpenseaProfileCollectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaProfileCreatedResponse = ModelOpenseaProfileCollectionsResponseDoc
OpenseaProfileCreatedParams = TypedDict('OpenseaProfileCreatedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_by': NotRequired[Literal['VOLUME', 'ONE_DAY_VOLUME', 'FLOOR_PRICE', 'SALES']],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaProfileItemsResponse = ModelOpenseaProfileItemsResponseDoc
OpenseaProfileItemsParams = TypedDict('OpenseaProfileItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaProfileSearchItemsResponse = ModelOpenseaItemSearchResponseDoc
OpenseaProfileSearchItemsParams = TypedDict('OpenseaProfileSearchItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'identifier': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaRankingsResponse = ModelOpenseaRankingsResponseDoc
OpenseaRankingsParams = TypedDict('OpenseaRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ranking': NotRequired[Literal['TOP', 'TRENDING', 'NEW']],
    'timeframe': NotRequired[Literal['ONE_HOUR', 'ONE_DAY', 'SEVEN_DAYS', 'THIRTY_DAYS', 'ALL_TIME']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaSearchCollectionsResponse = ModelOpenseaCollectionSearchResponseDoc
OpenseaSearchCollectionsParams = TypedDict('OpenseaSearchCollectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaTopMoversResponse = ModelOpenseaCollectionShelfResponseDoc
OpenseaTopMoversParams = TypedDict('OpenseaTopMoversParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

class OpenseaGroup:
    @overload
    def activity(self, **params: Unpack[OpenseaActivityStreamParams]) -> BinaryIO: ...
    @overload
    def activity(self, **params: Unpack[OpenseaActivityTextResponseParams]) -> str: ...
    @overload
    def activity(self, **params: Unpack[OpenseaActivityDefaultParams]) -> OpenseaActivityResponse: ...
    @overload
    def categories(self, **params: Unpack[OpenseaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[OpenseaCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[OpenseaCategoriesDefaultParams]) -> OpenseaCategoriesResponse: ...
    @overload
    def chains(self, **params: Unpack[OpenseaChainsStreamParams]) -> BinaryIO: ...
    @overload
    def chains(self, **params: Unpack[OpenseaChainsTextResponseParams]) -> str: ...
    @overload
    def chains(self, **params: Unpack[OpenseaChainsDefaultParams]) -> OpenseaChainsResponse: ...
    @overload
    def collection(self, **params: Unpack[OpenseaCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[OpenseaCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[OpenseaCollectionDefaultParams]) -> OpenseaCollectionResponse: ...
    @overload
    def collection_activity(self, **params: Unpack[OpenseaCollectionActivityStreamParams]) -> BinaryIO: ...
    @overload
    def collection_activity(self, **params: Unpack[OpenseaCollectionActivityTextResponseParams]) -> str: ...
    @overload
    def collection_activity(self, **params: Unpack[OpenseaCollectionActivityDefaultParams]) -> OpenseaCollectionActivityResponse: ...
    @overload
    def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsTextResponseParams]) -> str: ...
    @overload
    def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsDefaultParams]) -> OpenseaCollectionBestDealsResponse: ...
    @overload
    def collection_chart(self, **params: Unpack[OpenseaCollectionChartStreamParams]) -> BinaryIO: ...
    @overload
    def collection_chart(self, **params: Unpack[OpenseaCollectionChartTextResponseParams]) -> str: ...
    @overload
    def collection_chart(self, **params: Unpack[OpenseaCollectionChartDefaultParams]) -> OpenseaCollectionChartResponse: ...
    @overload
    def collection_depth(self, **params: Unpack[OpenseaCollectionDepthStreamParams]) -> BinaryIO: ...
    @overload
    def collection_depth(self, **params: Unpack[OpenseaCollectionDepthTextResponseParams]) -> str: ...
    @overload
    def collection_depth(self, **params: Unpack[OpenseaCollectionDepthDefaultParams]) -> OpenseaCollectionDepthResponse: ...
    @overload
    def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersStreamParams]) -> BinaryIO: ...
    @overload
    def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersTextResponseParams]) -> str: ...
    @overload
    def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersDefaultParams]) -> OpenseaCollectionHoldersResponse: ...
    @overload
    def collection_items(self, **params: Unpack[OpenseaCollectionItemsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_items(self, **params: Unpack[OpenseaCollectionItemsTextResponseParams]) -> str: ...
    @overload
    def collection_items(self, **params: Unpack[OpenseaCollectionItemsDefaultParams]) -> OpenseaCollectionItemsResponse: ...
    @overload
    def collection_offers(self, **params: Unpack[OpenseaCollectionOffersStreamParams]) -> BinaryIO: ...
    @overload
    def collection_offers(self, **params: Unpack[OpenseaCollectionOffersTextResponseParams]) -> str: ...
    @overload
    def collection_offers(self, **params: Unpack[OpenseaCollectionOffersDefaultParams]) -> OpenseaCollectionOffersResponse: ...
    @overload
    def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsTextResponseParams]) -> str: ...
    @overload
    def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsDefaultParams]) -> OpenseaCollectionRarestItemsResponse: ...
    @overload
    def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsTextResponseParams]) -> str: ...
    @overload
    def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsDefaultParams]) -> OpenseaCollectionSearchItemsResponse: ...
    @overload
    def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofStreamParams]) -> BinaryIO: ...
    @overload
    def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofTextResponseParams]) -> str: ...
    @overload
    def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofDefaultParams]) -> OpenseaCollectionSocialProofResponse: ...
    @overload
    def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesStreamParams]) -> BinaryIO: ...
    @overload
    def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesTextResponseParams]) -> str: ...
    @overload
    def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesDefaultParams]) -> OpenseaCollectionTopSalesResponse: ...
    @overload
    def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersStreamParams]) -> BinaryIO: ...
    @overload
    def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersTextResponseParams]) -> str: ...
    @overload
    def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersDefaultParams]) -> OpenseaCollectionTraitOffersResponse: ...
    @overload
    def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsTextResponseParams]) -> str: ...
    @overload
    def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsDefaultParams]) -> OpenseaCollectionTraitsResponse: ...
    @overload
    def collections(self, **params: Unpack[OpenseaCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[OpenseaCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[OpenseaCollectionsDefaultParams]) -> OpenseaCollectionsResponse: ...
    @overload
    def drops(self, **params: Unpack[OpenseaDropsStreamParams]) -> BinaryIO: ...
    @overload
    def drops(self, **params: Unpack[OpenseaDropsTextResponseParams]) -> str: ...
    @overload
    def drops(self, **params: Unpack[OpenseaDropsDefaultParams]) -> OpenseaDropsResponse: ...
    @overload
    def item(self, **params: Unpack[OpenseaItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[OpenseaItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[OpenseaItemDefaultParams]) -> OpenseaItemResponse: ...
    @overload
    def item_activity(self, **params: Unpack[OpenseaItemActivityStreamParams]) -> BinaryIO: ...
    @overload
    def item_activity(self, **params: Unpack[OpenseaItemActivityTextResponseParams]) -> str: ...
    @overload
    def item_activity(self, **params: Unpack[OpenseaItemActivityDefaultParams]) -> OpenseaItemActivityResponse: ...
    @overload
    def item_chart(self, **params: Unpack[OpenseaItemChartStreamParams]) -> BinaryIO: ...
    @overload
    def item_chart(self, **params: Unpack[OpenseaItemChartTextResponseParams]) -> str: ...
    @overload
    def item_chart(self, **params: Unpack[OpenseaItemChartDefaultParams]) -> OpenseaItemChartResponse: ...
    @overload
    def item_depth(self, **params: Unpack[OpenseaItemDepthStreamParams]) -> BinaryIO: ...
    @overload
    def item_depth(self, **params: Unpack[OpenseaItemDepthTextResponseParams]) -> str: ...
    @overload
    def item_depth(self, **params: Unpack[OpenseaItemDepthDefaultParams]) -> OpenseaItemDepthResponse: ...
    @overload
    def item_listings(self, **params: Unpack[OpenseaItemListingsStreamParams]) -> BinaryIO: ...
    @overload
    def item_listings(self, **params: Unpack[OpenseaItemListingsTextResponseParams]) -> str: ...
    @overload
    def item_listings(self, **params: Unpack[OpenseaItemListingsDefaultParams]) -> OpenseaItemListingsResponse: ...
    @overload
    def item_offers(self, **params: Unpack[OpenseaItemOffersStreamParams]) -> BinaryIO: ...
    @overload
    def item_offers(self, **params: Unpack[OpenseaItemOffersTextResponseParams]) -> str: ...
    @overload
    def item_offers(self, **params: Unpack[OpenseaItemOffersDefaultParams]) -> OpenseaItemOffersResponse: ...
    @overload
    def item_owners(self, **params: Unpack[OpenseaItemOwnersStreamParams]) -> BinaryIO: ...
    @overload
    def item_owners(self, **params: Unpack[OpenseaItemOwnersTextResponseParams]) -> str: ...
    @overload
    def item_owners(self, **params: Unpack[OpenseaItemOwnersDefaultParams]) -> OpenseaItemOwnersResponse: ...
    @overload
    def most_watched(self, **params: Unpack[OpenseaMostWatchedStreamParams]) -> BinaryIO: ...
    @overload
    def most_watched(self, **params: Unpack[OpenseaMostWatchedTextResponseParams]) -> str: ...
    @overload
    def most_watched(self, **params: Unpack[OpenseaMostWatchedDefaultParams]) -> OpenseaMostWatchedResponse: ...
    @overload
    def profile(self, **params: Unpack[OpenseaProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[OpenseaProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[OpenseaProfileDefaultParams]) -> OpenseaProfileResponse: ...
    @overload
    def profile_activity(self, **params: Unpack[OpenseaProfileActivityStreamParams]) -> BinaryIO: ...
    @overload
    def profile_activity(self, **params: Unpack[OpenseaProfileActivityTextResponseParams]) -> str: ...
    @overload
    def profile_activity(self, **params: Unpack[OpenseaProfileActivityDefaultParams]) -> OpenseaProfileActivityResponse: ...
    @overload
    def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsTextResponseParams]) -> str: ...
    @overload
    def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsDefaultParams]) -> OpenseaProfileCollectionsResponse: ...
    @overload
    def profile_created(self, **params: Unpack[OpenseaProfileCreatedStreamParams]) -> BinaryIO: ...
    @overload
    def profile_created(self, **params: Unpack[OpenseaProfileCreatedTextResponseParams]) -> str: ...
    @overload
    def profile_created(self, **params: Unpack[OpenseaProfileCreatedDefaultParams]) -> OpenseaProfileCreatedResponse: ...
    @overload
    def profile_items(self, **params: Unpack[OpenseaProfileItemsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_items(self, **params: Unpack[OpenseaProfileItemsTextResponseParams]) -> str: ...
    @overload
    def profile_items(self, **params: Unpack[OpenseaProfileItemsDefaultParams]) -> OpenseaProfileItemsResponse: ...
    @overload
    def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsTextResponseParams]) -> str: ...
    @overload
    def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsDefaultParams]) -> OpenseaProfileSearchItemsResponse: ...
    @overload
    def rankings(self, **params: Unpack[OpenseaRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[OpenseaRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[OpenseaRankingsDefaultParams]) -> OpenseaRankingsResponse: ...
    @overload
    def search_collections(self, **params: Unpack[OpenseaSearchCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def search_collections(self, **params: Unpack[OpenseaSearchCollectionsTextResponseParams]) -> str: ...
    @overload
    def search_collections(self, **params: Unpack[OpenseaSearchCollectionsDefaultParams]) -> OpenseaSearchCollectionsResponse: ...
    @overload
    def top_movers(self, **params: Unpack[OpenseaTopMoversStreamParams]) -> BinaryIO: ...
    @overload
    def top_movers(self, **params: Unpack[OpenseaTopMoversTextResponseParams]) -> str: ...
    @overload
    def top_movers(self, **params: Unpack[OpenseaTopMoversDefaultParams]) -> OpenseaTopMoversResponse: ...

OperationId = Literal[
    'opensea-activity',
    'opensea-categories',
    'opensea-chains',
    'opensea-collection',
    'opensea-collection-activity',
    'opensea-collection-best-deals',
    'opensea-collection-chart',
    'opensea-collection-depth',
    'opensea-collection-holders',
    'opensea-collection-items',
    'opensea-collection-offers',
    'opensea-collection-rarest-items',
    'opensea-collection-search-items',
    'opensea-collection-social-proof',
    'opensea-collection-top-sales',
    'opensea-collection-trait-offers',
    'opensea-collection-traits',
    'opensea-collections',
    'opensea-drops',
    'opensea-item',
    'opensea-item-activity',
    'opensea-item-chart',
    'opensea-item-depth',
    'opensea-item-listings',
    'opensea-item-offers',
    'opensea-item-owners',
    'opensea-most-watched',
    'opensea-profile',
    'opensea-profile-activity',
    'opensea-profile-collections',
    'opensea-profile-created',
    'opensea-profile-items',
    'opensea-profile-search-items',
    'opensea-rankings',
    'opensea-search-collections',
    'opensea-top-movers',
]

class CrawloraClient:
    opensea: OpenseaGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-activity'],
        params: OpenseaActivityParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-categories'],
        params: OpenseaCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-chains'],
        params: OpenseaChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaChainsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection'],
        params: OpenseaCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-activity'],
        params: OpenseaCollectionActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-best-deals'],
        params: OpenseaCollectionBestDealsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionBestDealsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-chart'],
        params: OpenseaCollectionChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionChartResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-depth'],
        params: OpenseaCollectionDepthParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionDepthResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-holders'],
        params: OpenseaCollectionHoldersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionHoldersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-items'],
        params: OpenseaCollectionItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-offers'],
        params: OpenseaCollectionOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionOffersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-rarest-items'],
        params: OpenseaCollectionRarestItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionRarestItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-search-items'],
        params: OpenseaCollectionSearchItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionSearchItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-social-proof'],
        params: OpenseaCollectionSocialProofParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionSocialProofResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-top-sales'],
        params: OpenseaCollectionTopSalesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionTopSalesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-trait-offers'],
        params: OpenseaCollectionTraitOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionTraitOffersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collection-traits'],
        params: OpenseaCollectionTraitsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionTraitsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-collections'],
        params: OpenseaCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-drops'],
        params: OpenseaDropsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaDropsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-item'],
        params: OpenseaItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-item-activity'],
        params: OpenseaItemActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-item-chart'],
        params: OpenseaItemChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemChartResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-item-depth'],
        params: OpenseaItemDepthParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemDepthResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-item-listings'],
        params: OpenseaItemListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemListingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-item-offers'],
        params: OpenseaItemOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemOffersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-item-owners'],
        params: OpenseaItemOwnersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemOwnersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-most-watched'],
        params: OpenseaMostWatchedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaMostWatchedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-profile'],
        params: OpenseaProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-profile-activity'],
        params: OpenseaProfileActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-profile-collections'],
        params: OpenseaProfileCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileCollectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-profile-created'],
        params: OpenseaProfileCreatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileCreatedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-profile-items'],
        params: OpenseaProfileItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-profile-search-items'],
        params: OpenseaProfileSearchItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileSearchItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-rankings'],
        params: OpenseaRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-search-collections'],
        params: OpenseaSearchCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaSearchCollectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['opensea-top-movers'],
        params: OpenseaTopMoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaTopMoversResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-activity'],
        params: OpenseaActivityParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-categories'],
        params: OpenseaCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-chains'],
        params: OpenseaChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaChainsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection'],
        params: OpenseaCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-activity'],
        params: OpenseaCollectionActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-best-deals'],
        params: OpenseaCollectionBestDealsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionBestDealsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-chart'],
        params: OpenseaCollectionChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionChartResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-depth'],
        params: OpenseaCollectionDepthParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionDepthResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-holders'],
        params: OpenseaCollectionHoldersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionHoldersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-items'],
        params: OpenseaCollectionItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-offers'],
        params: OpenseaCollectionOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionOffersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-rarest-items'],
        params: OpenseaCollectionRarestItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionRarestItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-search-items'],
        params: OpenseaCollectionSearchItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionSearchItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-social-proof'],
        params: OpenseaCollectionSocialProofParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionSocialProofResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-top-sales'],
        params: OpenseaCollectionTopSalesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionTopSalesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-trait-offers'],
        params: OpenseaCollectionTraitOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionTraitOffersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collection-traits'],
        params: OpenseaCollectionTraitsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionTraitsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-collections'],
        params: OpenseaCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaCollectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-drops'],
        params: OpenseaDropsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaDropsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-item'],
        params: OpenseaItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-item-activity'],
        params: OpenseaItemActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-item-chart'],
        params: OpenseaItemChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemChartResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-item-depth'],
        params: OpenseaItemDepthParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemDepthResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-item-listings'],
        params: OpenseaItemListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemListingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-item-offers'],
        params: OpenseaItemOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemOffersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-item-owners'],
        params: OpenseaItemOwnersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaItemOwnersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-most-watched'],
        params: OpenseaMostWatchedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaMostWatchedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-profile'],
        params: OpenseaProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-profile-activity'],
        params: OpenseaProfileActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-profile-collections'],
        params: OpenseaProfileCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileCollectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-profile-created'],
        params: OpenseaProfileCreatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileCreatedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-profile-items'],
        params: OpenseaProfileItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-profile-search-items'],
        params: OpenseaProfileSearchItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaProfileSearchItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-rankings'],
        params: OpenseaRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-search-collections'],
        params: OpenseaSearchCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaSearchCollectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['opensea-top-movers'],
        params: OpenseaTopMoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> OpenseaTopMoversResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class OpenSeaClient(CrawloraClient):
    def __enter__(self) -> OpenSeaClient: ...
    @overload
    def activity(self, **params: Unpack[OpenseaActivityStreamParams]) -> BinaryIO: ...
    @overload
    def activity(self, **params: Unpack[OpenseaActivityTextResponseParams]) -> str: ...
    @overload
    def activity(self, **params: Unpack[OpenseaActivityDefaultParams]) -> OpenseaActivityResponse: ...
    @overload
    def categories(self, **params: Unpack[OpenseaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[OpenseaCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[OpenseaCategoriesDefaultParams]) -> OpenseaCategoriesResponse: ...
    @overload
    def chains(self, **params: Unpack[OpenseaChainsStreamParams]) -> BinaryIO: ...
    @overload
    def chains(self, **params: Unpack[OpenseaChainsTextResponseParams]) -> str: ...
    @overload
    def chains(self, **params: Unpack[OpenseaChainsDefaultParams]) -> OpenseaChainsResponse: ...
    @overload
    def collection(self, **params: Unpack[OpenseaCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[OpenseaCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[OpenseaCollectionDefaultParams]) -> OpenseaCollectionResponse: ...
    @overload
    def collection_activity(self, **params: Unpack[OpenseaCollectionActivityStreamParams]) -> BinaryIO: ...
    @overload
    def collection_activity(self, **params: Unpack[OpenseaCollectionActivityTextResponseParams]) -> str: ...
    @overload
    def collection_activity(self, **params: Unpack[OpenseaCollectionActivityDefaultParams]) -> OpenseaCollectionActivityResponse: ...
    @overload
    def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsTextResponseParams]) -> str: ...
    @overload
    def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsDefaultParams]) -> OpenseaCollectionBestDealsResponse: ...
    @overload
    def collection_chart(self, **params: Unpack[OpenseaCollectionChartStreamParams]) -> BinaryIO: ...
    @overload
    def collection_chart(self, **params: Unpack[OpenseaCollectionChartTextResponseParams]) -> str: ...
    @overload
    def collection_chart(self, **params: Unpack[OpenseaCollectionChartDefaultParams]) -> OpenseaCollectionChartResponse: ...
    @overload
    def collection_depth(self, **params: Unpack[OpenseaCollectionDepthStreamParams]) -> BinaryIO: ...
    @overload
    def collection_depth(self, **params: Unpack[OpenseaCollectionDepthTextResponseParams]) -> str: ...
    @overload
    def collection_depth(self, **params: Unpack[OpenseaCollectionDepthDefaultParams]) -> OpenseaCollectionDepthResponse: ...
    @overload
    def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersStreamParams]) -> BinaryIO: ...
    @overload
    def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersTextResponseParams]) -> str: ...
    @overload
    def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersDefaultParams]) -> OpenseaCollectionHoldersResponse: ...
    @overload
    def collection_items(self, **params: Unpack[OpenseaCollectionItemsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_items(self, **params: Unpack[OpenseaCollectionItemsTextResponseParams]) -> str: ...
    @overload
    def collection_items(self, **params: Unpack[OpenseaCollectionItemsDefaultParams]) -> OpenseaCollectionItemsResponse: ...
    @overload
    def collection_offers(self, **params: Unpack[OpenseaCollectionOffersStreamParams]) -> BinaryIO: ...
    @overload
    def collection_offers(self, **params: Unpack[OpenseaCollectionOffersTextResponseParams]) -> str: ...
    @overload
    def collection_offers(self, **params: Unpack[OpenseaCollectionOffersDefaultParams]) -> OpenseaCollectionOffersResponse: ...
    @overload
    def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsTextResponseParams]) -> str: ...
    @overload
    def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsDefaultParams]) -> OpenseaCollectionRarestItemsResponse: ...
    @overload
    def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsTextResponseParams]) -> str: ...
    @overload
    def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsDefaultParams]) -> OpenseaCollectionSearchItemsResponse: ...
    @overload
    def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofStreamParams]) -> BinaryIO: ...
    @overload
    def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofTextResponseParams]) -> str: ...
    @overload
    def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofDefaultParams]) -> OpenseaCollectionSocialProofResponse: ...
    @overload
    def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesStreamParams]) -> BinaryIO: ...
    @overload
    def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesTextResponseParams]) -> str: ...
    @overload
    def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesDefaultParams]) -> OpenseaCollectionTopSalesResponse: ...
    @overload
    def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersStreamParams]) -> BinaryIO: ...
    @overload
    def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersTextResponseParams]) -> str: ...
    @overload
    def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersDefaultParams]) -> OpenseaCollectionTraitOffersResponse: ...
    @overload
    def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsTextResponseParams]) -> str: ...
    @overload
    def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsDefaultParams]) -> OpenseaCollectionTraitsResponse: ...
    @overload
    def collections(self, **params: Unpack[OpenseaCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[OpenseaCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[OpenseaCollectionsDefaultParams]) -> OpenseaCollectionsResponse: ...
    @overload
    def drops(self, **params: Unpack[OpenseaDropsStreamParams]) -> BinaryIO: ...
    @overload
    def drops(self, **params: Unpack[OpenseaDropsTextResponseParams]) -> str: ...
    @overload
    def drops(self, **params: Unpack[OpenseaDropsDefaultParams]) -> OpenseaDropsResponse: ...
    @overload
    def item(self, **params: Unpack[OpenseaItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[OpenseaItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[OpenseaItemDefaultParams]) -> OpenseaItemResponse: ...
    @overload
    def item_activity(self, **params: Unpack[OpenseaItemActivityStreamParams]) -> BinaryIO: ...
    @overload
    def item_activity(self, **params: Unpack[OpenseaItemActivityTextResponseParams]) -> str: ...
    @overload
    def item_activity(self, **params: Unpack[OpenseaItemActivityDefaultParams]) -> OpenseaItemActivityResponse: ...
    @overload
    def item_chart(self, **params: Unpack[OpenseaItemChartStreamParams]) -> BinaryIO: ...
    @overload
    def item_chart(self, **params: Unpack[OpenseaItemChartTextResponseParams]) -> str: ...
    @overload
    def item_chart(self, **params: Unpack[OpenseaItemChartDefaultParams]) -> OpenseaItemChartResponse: ...
    @overload
    def item_depth(self, **params: Unpack[OpenseaItemDepthStreamParams]) -> BinaryIO: ...
    @overload
    def item_depth(self, **params: Unpack[OpenseaItemDepthTextResponseParams]) -> str: ...
    @overload
    def item_depth(self, **params: Unpack[OpenseaItemDepthDefaultParams]) -> OpenseaItemDepthResponse: ...
    @overload
    def item_listings(self, **params: Unpack[OpenseaItemListingsStreamParams]) -> BinaryIO: ...
    @overload
    def item_listings(self, **params: Unpack[OpenseaItemListingsTextResponseParams]) -> str: ...
    @overload
    def item_listings(self, **params: Unpack[OpenseaItemListingsDefaultParams]) -> OpenseaItemListingsResponse: ...
    @overload
    def item_offers(self, **params: Unpack[OpenseaItemOffersStreamParams]) -> BinaryIO: ...
    @overload
    def item_offers(self, **params: Unpack[OpenseaItemOffersTextResponseParams]) -> str: ...
    @overload
    def item_offers(self, **params: Unpack[OpenseaItemOffersDefaultParams]) -> OpenseaItemOffersResponse: ...
    @overload
    def item_owners(self, **params: Unpack[OpenseaItemOwnersStreamParams]) -> BinaryIO: ...
    @overload
    def item_owners(self, **params: Unpack[OpenseaItemOwnersTextResponseParams]) -> str: ...
    @overload
    def item_owners(self, **params: Unpack[OpenseaItemOwnersDefaultParams]) -> OpenseaItemOwnersResponse: ...
    @overload
    def most_watched(self, **params: Unpack[OpenseaMostWatchedStreamParams]) -> BinaryIO: ...
    @overload
    def most_watched(self, **params: Unpack[OpenseaMostWatchedTextResponseParams]) -> str: ...
    @overload
    def most_watched(self, **params: Unpack[OpenseaMostWatchedDefaultParams]) -> OpenseaMostWatchedResponse: ...
    @overload
    def profile(self, **params: Unpack[OpenseaProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[OpenseaProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[OpenseaProfileDefaultParams]) -> OpenseaProfileResponse: ...
    @overload
    def profile_activity(self, **params: Unpack[OpenseaProfileActivityStreamParams]) -> BinaryIO: ...
    @overload
    def profile_activity(self, **params: Unpack[OpenseaProfileActivityTextResponseParams]) -> str: ...
    @overload
    def profile_activity(self, **params: Unpack[OpenseaProfileActivityDefaultParams]) -> OpenseaProfileActivityResponse: ...
    @overload
    def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsTextResponseParams]) -> str: ...
    @overload
    def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsDefaultParams]) -> OpenseaProfileCollectionsResponse: ...
    @overload
    def profile_created(self, **params: Unpack[OpenseaProfileCreatedStreamParams]) -> BinaryIO: ...
    @overload
    def profile_created(self, **params: Unpack[OpenseaProfileCreatedTextResponseParams]) -> str: ...
    @overload
    def profile_created(self, **params: Unpack[OpenseaProfileCreatedDefaultParams]) -> OpenseaProfileCreatedResponse: ...
    @overload
    def profile_items(self, **params: Unpack[OpenseaProfileItemsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_items(self, **params: Unpack[OpenseaProfileItemsTextResponseParams]) -> str: ...
    @overload
    def profile_items(self, **params: Unpack[OpenseaProfileItemsDefaultParams]) -> OpenseaProfileItemsResponse: ...
    @overload
    def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsTextResponseParams]) -> str: ...
    @overload
    def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsDefaultParams]) -> OpenseaProfileSearchItemsResponse: ...
    @overload
    def rankings(self, **params: Unpack[OpenseaRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[OpenseaRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[OpenseaRankingsDefaultParams]) -> OpenseaRankingsResponse: ...
    @overload
    def search_collections(self, **params: Unpack[OpenseaSearchCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def search_collections(self, **params: Unpack[OpenseaSearchCollectionsTextResponseParams]) -> str: ...
    @overload
    def search_collections(self, **params: Unpack[OpenseaSearchCollectionsDefaultParams]) -> OpenseaSearchCollectionsResponse: ...
    @overload
    def top_movers(self, **params: Unpack[OpenseaTopMoversStreamParams]) -> BinaryIO: ...
    @overload
    def top_movers(self, **params: Unpack[OpenseaTopMoversTextResponseParams]) -> str: ...
    @overload
    def top_movers(self, **params: Unpack[OpenseaTopMoversDefaultParams]) -> OpenseaTopMoversResponse: ...

class AsyncOpenSeaClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncOpenSeaClient: ...
    opensea: _AsyncOpenseaGroup
    @overload
    async def activity(self, **params: Unpack[OpenseaActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def activity(self, **params: Unpack[OpenseaActivityTextResponseParams]) -> str: ...
    @overload
    async def activity(self, **params: Unpack[OpenseaActivityDefaultParams]) -> OpenseaActivityResponse: ...
    @overload
    async def categories(self, **params: Unpack[OpenseaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[OpenseaCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[OpenseaCategoriesDefaultParams]) -> OpenseaCategoriesResponse: ...
    @overload
    async def chains(self, **params: Unpack[OpenseaChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def chains(self, **params: Unpack[OpenseaChainsTextResponseParams]) -> str: ...
    @overload
    async def chains(self, **params: Unpack[OpenseaChainsDefaultParams]) -> OpenseaChainsResponse: ...
    @overload
    async def collection(self, **params: Unpack[OpenseaCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[OpenseaCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[OpenseaCollectionDefaultParams]) -> OpenseaCollectionResponse: ...
    @overload
    async def collection_activity(self, **params: Unpack[OpenseaCollectionActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_activity(self, **params: Unpack[OpenseaCollectionActivityTextResponseParams]) -> str: ...
    @overload
    async def collection_activity(self, **params: Unpack[OpenseaCollectionActivityDefaultParams]) -> OpenseaCollectionActivityResponse: ...
    @overload
    async def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsTextResponseParams]) -> str: ...
    @overload
    async def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsDefaultParams]) -> OpenseaCollectionBestDealsResponse: ...
    @overload
    async def collection_chart(self, **params: Unpack[OpenseaCollectionChartStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_chart(self, **params: Unpack[OpenseaCollectionChartTextResponseParams]) -> str: ...
    @overload
    async def collection_chart(self, **params: Unpack[OpenseaCollectionChartDefaultParams]) -> OpenseaCollectionChartResponse: ...
    @overload
    async def collection_depth(self, **params: Unpack[OpenseaCollectionDepthStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_depth(self, **params: Unpack[OpenseaCollectionDepthTextResponseParams]) -> str: ...
    @overload
    async def collection_depth(self, **params: Unpack[OpenseaCollectionDepthDefaultParams]) -> OpenseaCollectionDepthResponse: ...
    @overload
    async def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersTextResponseParams]) -> str: ...
    @overload
    async def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersDefaultParams]) -> OpenseaCollectionHoldersResponse: ...
    @overload
    async def collection_items(self, **params: Unpack[OpenseaCollectionItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_items(self, **params: Unpack[OpenseaCollectionItemsTextResponseParams]) -> str: ...
    @overload
    async def collection_items(self, **params: Unpack[OpenseaCollectionItemsDefaultParams]) -> OpenseaCollectionItemsResponse: ...
    @overload
    async def collection_offers(self, **params: Unpack[OpenseaCollectionOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_offers(self, **params: Unpack[OpenseaCollectionOffersTextResponseParams]) -> str: ...
    @overload
    async def collection_offers(self, **params: Unpack[OpenseaCollectionOffersDefaultParams]) -> OpenseaCollectionOffersResponse: ...
    @overload
    async def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsTextResponseParams]) -> str: ...
    @overload
    async def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsDefaultParams]) -> OpenseaCollectionRarestItemsResponse: ...
    @overload
    async def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsTextResponseParams]) -> str: ...
    @overload
    async def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsDefaultParams]) -> OpenseaCollectionSearchItemsResponse: ...
    @overload
    async def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofTextResponseParams]) -> str: ...
    @overload
    async def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofDefaultParams]) -> OpenseaCollectionSocialProofResponse: ...
    @overload
    async def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesTextResponseParams]) -> str: ...
    @overload
    async def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesDefaultParams]) -> OpenseaCollectionTopSalesResponse: ...
    @overload
    async def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersTextResponseParams]) -> str: ...
    @overload
    async def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersDefaultParams]) -> OpenseaCollectionTraitOffersResponse: ...
    @overload
    async def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsTextResponseParams]) -> str: ...
    @overload
    async def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsDefaultParams]) -> OpenseaCollectionTraitsResponse: ...
    @overload
    async def collections(self, **params: Unpack[OpenseaCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[OpenseaCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[OpenseaCollectionsDefaultParams]) -> OpenseaCollectionsResponse: ...
    @overload
    async def drops(self, **params: Unpack[OpenseaDropsStreamParams]) -> BinaryIO: ...
    @overload
    async def drops(self, **params: Unpack[OpenseaDropsTextResponseParams]) -> str: ...
    @overload
    async def drops(self, **params: Unpack[OpenseaDropsDefaultParams]) -> OpenseaDropsResponse: ...
    @overload
    async def item(self, **params: Unpack[OpenseaItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[OpenseaItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[OpenseaItemDefaultParams]) -> OpenseaItemResponse: ...
    @overload
    async def item_activity(self, **params: Unpack[OpenseaItemActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def item_activity(self, **params: Unpack[OpenseaItemActivityTextResponseParams]) -> str: ...
    @overload
    async def item_activity(self, **params: Unpack[OpenseaItemActivityDefaultParams]) -> OpenseaItemActivityResponse: ...
    @overload
    async def item_chart(self, **params: Unpack[OpenseaItemChartStreamParams]) -> BinaryIO: ...
    @overload
    async def item_chart(self, **params: Unpack[OpenseaItemChartTextResponseParams]) -> str: ...
    @overload
    async def item_chart(self, **params: Unpack[OpenseaItemChartDefaultParams]) -> OpenseaItemChartResponse: ...
    @overload
    async def item_depth(self, **params: Unpack[OpenseaItemDepthStreamParams]) -> BinaryIO: ...
    @overload
    async def item_depth(self, **params: Unpack[OpenseaItemDepthTextResponseParams]) -> str: ...
    @overload
    async def item_depth(self, **params: Unpack[OpenseaItemDepthDefaultParams]) -> OpenseaItemDepthResponse: ...
    @overload
    async def item_listings(self, **params: Unpack[OpenseaItemListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def item_listings(self, **params: Unpack[OpenseaItemListingsTextResponseParams]) -> str: ...
    @overload
    async def item_listings(self, **params: Unpack[OpenseaItemListingsDefaultParams]) -> OpenseaItemListingsResponse: ...
    @overload
    async def item_offers(self, **params: Unpack[OpenseaItemOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def item_offers(self, **params: Unpack[OpenseaItemOffersTextResponseParams]) -> str: ...
    @overload
    async def item_offers(self, **params: Unpack[OpenseaItemOffersDefaultParams]) -> OpenseaItemOffersResponse: ...
    @overload
    async def item_owners(self, **params: Unpack[OpenseaItemOwnersStreamParams]) -> BinaryIO: ...
    @overload
    async def item_owners(self, **params: Unpack[OpenseaItemOwnersTextResponseParams]) -> str: ...
    @overload
    async def item_owners(self, **params: Unpack[OpenseaItemOwnersDefaultParams]) -> OpenseaItemOwnersResponse: ...
    @overload
    async def most_watched(self, **params: Unpack[OpenseaMostWatchedStreamParams]) -> BinaryIO: ...
    @overload
    async def most_watched(self, **params: Unpack[OpenseaMostWatchedTextResponseParams]) -> str: ...
    @overload
    async def most_watched(self, **params: Unpack[OpenseaMostWatchedDefaultParams]) -> OpenseaMostWatchedResponse: ...
    @overload
    async def profile(self, **params: Unpack[OpenseaProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[OpenseaProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[OpenseaProfileDefaultParams]) -> OpenseaProfileResponse: ...
    @overload
    async def profile_activity(self, **params: Unpack[OpenseaProfileActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_activity(self, **params: Unpack[OpenseaProfileActivityTextResponseParams]) -> str: ...
    @overload
    async def profile_activity(self, **params: Unpack[OpenseaProfileActivityDefaultParams]) -> OpenseaProfileActivityResponse: ...
    @overload
    async def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsTextResponseParams]) -> str: ...
    @overload
    async def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsDefaultParams]) -> OpenseaProfileCollectionsResponse: ...
    @overload
    async def profile_created(self, **params: Unpack[OpenseaProfileCreatedStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_created(self, **params: Unpack[OpenseaProfileCreatedTextResponseParams]) -> str: ...
    @overload
    async def profile_created(self, **params: Unpack[OpenseaProfileCreatedDefaultParams]) -> OpenseaProfileCreatedResponse: ...
    @overload
    async def profile_items(self, **params: Unpack[OpenseaProfileItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_items(self, **params: Unpack[OpenseaProfileItemsTextResponseParams]) -> str: ...
    @overload
    async def profile_items(self, **params: Unpack[OpenseaProfileItemsDefaultParams]) -> OpenseaProfileItemsResponse: ...
    @overload
    async def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsTextResponseParams]) -> str: ...
    @overload
    async def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsDefaultParams]) -> OpenseaProfileSearchItemsResponse: ...
    @overload
    async def rankings(self, **params: Unpack[OpenseaRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[OpenseaRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[OpenseaRankingsDefaultParams]) -> OpenseaRankingsResponse: ...
    @overload
    async def search_collections(self, **params: Unpack[OpenseaSearchCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_collections(self, **params: Unpack[OpenseaSearchCollectionsTextResponseParams]) -> str: ...
    @overload
    async def search_collections(self, **params: Unpack[OpenseaSearchCollectionsDefaultParams]) -> OpenseaSearchCollectionsResponse: ...
    @overload
    async def top_movers(self, **params: Unpack[OpenseaTopMoversStreamParams]) -> BinaryIO: ...
    @overload
    async def top_movers(self, **params: Unpack[OpenseaTopMoversTextResponseParams]) -> str: ...
    @overload
    async def top_movers(self, **params: Unpack[OpenseaTopMoversDefaultParams]) -> OpenseaTopMoversResponse: ...

class _AsyncOpenseaGroup:
    @overload
    async def activity(self, **params: Unpack[OpenseaActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def activity(self, **params: Unpack[OpenseaActivityTextResponseParams]) -> str: ...
    @overload
    async def activity(self, **params: Unpack[OpenseaActivityDefaultParams]) -> OpenseaActivityResponse: ...
    @overload
    async def categories(self, **params: Unpack[OpenseaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[OpenseaCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[OpenseaCategoriesDefaultParams]) -> OpenseaCategoriesResponse: ...
    @overload
    async def chains(self, **params: Unpack[OpenseaChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def chains(self, **params: Unpack[OpenseaChainsTextResponseParams]) -> str: ...
    @overload
    async def chains(self, **params: Unpack[OpenseaChainsDefaultParams]) -> OpenseaChainsResponse: ...
    @overload
    async def collection(self, **params: Unpack[OpenseaCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[OpenseaCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[OpenseaCollectionDefaultParams]) -> OpenseaCollectionResponse: ...
    @overload
    async def collection_activity(self, **params: Unpack[OpenseaCollectionActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_activity(self, **params: Unpack[OpenseaCollectionActivityTextResponseParams]) -> str: ...
    @overload
    async def collection_activity(self, **params: Unpack[OpenseaCollectionActivityDefaultParams]) -> OpenseaCollectionActivityResponse: ...
    @overload
    async def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsTextResponseParams]) -> str: ...
    @overload
    async def collection_best_deals(self, **params: Unpack[OpenseaCollectionBestDealsDefaultParams]) -> OpenseaCollectionBestDealsResponse: ...
    @overload
    async def collection_chart(self, **params: Unpack[OpenseaCollectionChartStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_chart(self, **params: Unpack[OpenseaCollectionChartTextResponseParams]) -> str: ...
    @overload
    async def collection_chart(self, **params: Unpack[OpenseaCollectionChartDefaultParams]) -> OpenseaCollectionChartResponse: ...
    @overload
    async def collection_depth(self, **params: Unpack[OpenseaCollectionDepthStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_depth(self, **params: Unpack[OpenseaCollectionDepthTextResponseParams]) -> str: ...
    @overload
    async def collection_depth(self, **params: Unpack[OpenseaCollectionDepthDefaultParams]) -> OpenseaCollectionDepthResponse: ...
    @overload
    async def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersTextResponseParams]) -> str: ...
    @overload
    async def collection_holders(self, **params: Unpack[OpenseaCollectionHoldersDefaultParams]) -> OpenseaCollectionHoldersResponse: ...
    @overload
    async def collection_items(self, **params: Unpack[OpenseaCollectionItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_items(self, **params: Unpack[OpenseaCollectionItemsTextResponseParams]) -> str: ...
    @overload
    async def collection_items(self, **params: Unpack[OpenseaCollectionItemsDefaultParams]) -> OpenseaCollectionItemsResponse: ...
    @overload
    async def collection_offers(self, **params: Unpack[OpenseaCollectionOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_offers(self, **params: Unpack[OpenseaCollectionOffersTextResponseParams]) -> str: ...
    @overload
    async def collection_offers(self, **params: Unpack[OpenseaCollectionOffersDefaultParams]) -> OpenseaCollectionOffersResponse: ...
    @overload
    async def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsTextResponseParams]) -> str: ...
    @overload
    async def collection_rarest_items(self, **params: Unpack[OpenseaCollectionRarestItemsDefaultParams]) -> OpenseaCollectionRarestItemsResponse: ...
    @overload
    async def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsTextResponseParams]) -> str: ...
    @overload
    async def collection_search_items(self, **params: Unpack[OpenseaCollectionSearchItemsDefaultParams]) -> OpenseaCollectionSearchItemsResponse: ...
    @overload
    async def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofTextResponseParams]) -> str: ...
    @overload
    async def collection_social_proof(self, **params: Unpack[OpenseaCollectionSocialProofDefaultParams]) -> OpenseaCollectionSocialProofResponse: ...
    @overload
    async def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesTextResponseParams]) -> str: ...
    @overload
    async def collection_top_sales(self, **params: Unpack[OpenseaCollectionTopSalesDefaultParams]) -> OpenseaCollectionTopSalesResponse: ...
    @overload
    async def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersTextResponseParams]) -> str: ...
    @overload
    async def collection_trait_offers(self, **params: Unpack[OpenseaCollectionTraitOffersDefaultParams]) -> OpenseaCollectionTraitOffersResponse: ...
    @overload
    async def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsTextResponseParams]) -> str: ...
    @overload
    async def collection_traits(self, **params: Unpack[OpenseaCollectionTraitsDefaultParams]) -> OpenseaCollectionTraitsResponse: ...
    @overload
    async def collections(self, **params: Unpack[OpenseaCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[OpenseaCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[OpenseaCollectionsDefaultParams]) -> OpenseaCollectionsResponse: ...
    @overload
    async def drops(self, **params: Unpack[OpenseaDropsStreamParams]) -> BinaryIO: ...
    @overload
    async def drops(self, **params: Unpack[OpenseaDropsTextResponseParams]) -> str: ...
    @overload
    async def drops(self, **params: Unpack[OpenseaDropsDefaultParams]) -> OpenseaDropsResponse: ...
    @overload
    async def item(self, **params: Unpack[OpenseaItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[OpenseaItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[OpenseaItemDefaultParams]) -> OpenseaItemResponse: ...
    @overload
    async def item_activity(self, **params: Unpack[OpenseaItemActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def item_activity(self, **params: Unpack[OpenseaItemActivityTextResponseParams]) -> str: ...
    @overload
    async def item_activity(self, **params: Unpack[OpenseaItemActivityDefaultParams]) -> OpenseaItemActivityResponse: ...
    @overload
    async def item_chart(self, **params: Unpack[OpenseaItemChartStreamParams]) -> BinaryIO: ...
    @overload
    async def item_chart(self, **params: Unpack[OpenseaItemChartTextResponseParams]) -> str: ...
    @overload
    async def item_chart(self, **params: Unpack[OpenseaItemChartDefaultParams]) -> OpenseaItemChartResponse: ...
    @overload
    async def item_depth(self, **params: Unpack[OpenseaItemDepthStreamParams]) -> BinaryIO: ...
    @overload
    async def item_depth(self, **params: Unpack[OpenseaItemDepthTextResponseParams]) -> str: ...
    @overload
    async def item_depth(self, **params: Unpack[OpenseaItemDepthDefaultParams]) -> OpenseaItemDepthResponse: ...
    @overload
    async def item_listings(self, **params: Unpack[OpenseaItemListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def item_listings(self, **params: Unpack[OpenseaItemListingsTextResponseParams]) -> str: ...
    @overload
    async def item_listings(self, **params: Unpack[OpenseaItemListingsDefaultParams]) -> OpenseaItemListingsResponse: ...
    @overload
    async def item_offers(self, **params: Unpack[OpenseaItemOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def item_offers(self, **params: Unpack[OpenseaItemOffersTextResponseParams]) -> str: ...
    @overload
    async def item_offers(self, **params: Unpack[OpenseaItemOffersDefaultParams]) -> OpenseaItemOffersResponse: ...
    @overload
    async def item_owners(self, **params: Unpack[OpenseaItemOwnersStreamParams]) -> BinaryIO: ...
    @overload
    async def item_owners(self, **params: Unpack[OpenseaItemOwnersTextResponseParams]) -> str: ...
    @overload
    async def item_owners(self, **params: Unpack[OpenseaItemOwnersDefaultParams]) -> OpenseaItemOwnersResponse: ...
    @overload
    async def most_watched(self, **params: Unpack[OpenseaMostWatchedStreamParams]) -> BinaryIO: ...
    @overload
    async def most_watched(self, **params: Unpack[OpenseaMostWatchedTextResponseParams]) -> str: ...
    @overload
    async def most_watched(self, **params: Unpack[OpenseaMostWatchedDefaultParams]) -> OpenseaMostWatchedResponse: ...
    @overload
    async def profile(self, **params: Unpack[OpenseaProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[OpenseaProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[OpenseaProfileDefaultParams]) -> OpenseaProfileResponse: ...
    @overload
    async def profile_activity(self, **params: Unpack[OpenseaProfileActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_activity(self, **params: Unpack[OpenseaProfileActivityTextResponseParams]) -> str: ...
    @overload
    async def profile_activity(self, **params: Unpack[OpenseaProfileActivityDefaultParams]) -> OpenseaProfileActivityResponse: ...
    @overload
    async def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsTextResponseParams]) -> str: ...
    @overload
    async def profile_collections(self, **params: Unpack[OpenseaProfileCollectionsDefaultParams]) -> OpenseaProfileCollectionsResponse: ...
    @overload
    async def profile_created(self, **params: Unpack[OpenseaProfileCreatedStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_created(self, **params: Unpack[OpenseaProfileCreatedTextResponseParams]) -> str: ...
    @overload
    async def profile_created(self, **params: Unpack[OpenseaProfileCreatedDefaultParams]) -> OpenseaProfileCreatedResponse: ...
    @overload
    async def profile_items(self, **params: Unpack[OpenseaProfileItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_items(self, **params: Unpack[OpenseaProfileItemsTextResponseParams]) -> str: ...
    @overload
    async def profile_items(self, **params: Unpack[OpenseaProfileItemsDefaultParams]) -> OpenseaProfileItemsResponse: ...
    @overload
    async def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsTextResponseParams]) -> str: ...
    @overload
    async def profile_search_items(self, **params: Unpack[OpenseaProfileSearchItemsDefaultParams]) -> OpenseaProfileSearchItemsResponse: ...
    @overload
    async def rankings(self, **params: Unpack[OpenseaRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[OpenseaRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[OpenseaRankingsDefaultParams]) -> OpenseaRankingsResponse: ...
    @overload
    async def search_collections(self, **params: Unpack[OpenseaSearchCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_collections(self, **params: Unpack[OpenseaSearchCollectionsTextResponseParams]) -> str: ...
    @overload
    async def search_collections(self, **params: Unpack[OpenseaSearchCollectionsDefaultParams]) -> OpenseaSearchCollectionsResponse: ...
    @overload
    async def top_movers(self, **params: Unpack[OpenseaTopMoversStreamParams]) -> BinaryIO: ...
    @overload
    async def top_movers(self, **params: Unpack[OpenseaTopMoversTextResponseParams]) -> str: ...
    @overload
    async def top_movers(self, **params: Unpack[OpenseaTopMoversDefaultParams]) -> OpenseaTopMoversResponse: ...

OpenseaActivityDefaultParams = TypedDict('OpenseaActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaActivityTextResponseParams = TypedDict('OpenseaActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaActivityStreamParams = TypedDict('OpenseaActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaCategoriesDefaultParams = TypedDict('OpenseaCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

OpenseaCategoriesTextResponseParams = TypedDict('OpenseaCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

OpenseaCategoriesStreamParams = TypedDict('OpenseaCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

OpenseaChainsDefaultParams = TypedDict('OpenseaChainsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

OpenseaChainsTextResponseParams = TypedDict('OpenseaChainsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

OpenseaChainsStreamParams = TypedDict('OpenseaChainsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

OpenseaCollectionDefaultParams = TypedDict('OpenseaCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionTextResponseParams = TypedDict('OpenseaCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionStreamParams = TypedDict('OpenseaCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionActivityDefaultParams = TypedDict('OpenseaCollectionActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaCollectionActivityTextResponseParams = TypedDict('OpenseaCollectionActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaCollectionActivityStreamParams = TypedDict('OpenseaCollectionActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaCollectionBestDealsDefaultParams = TypedDict('OpenseaCollectionBestDealsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionBestDealsTextResponseParams = TypedDict('OpenseaCollectionBestDealsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionBestDealsStreamParams = TypedDict('OpenseaCollectionBestDealsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionChartDefaultParams = TypedDict('OpenseaCollectionChartDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'metric': NotRequired[Literal['floor_price', 'volume']],
    'timeframe': NotRequired[Literal['ONE_HOUR', 'ONE_DAY', 'SEVEN_DAYS', 'THIRTY_DAYS', 'ALL_TIME']],
}, total=False)

OpenseaCollectionChartTextResponseParams = TypedDict('OpenseaCollectionChartTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'metric': NotRequired[Literal['floor_price', 'volume']],
    'timeframe': NotRequired[Literal['ONE_HOUR', 'ONE_DAY', 'SEVEN_DAYS', 'THIRTY_DAYS', 'ALL_TIME']],
}, total=False)

OpenseaCollectionChartStreamParams = TypedDict('OpenseaCollectionChartStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'metric': NotRequired[Literal['floor_price', 'volume']],
    'timeframe': NotRequired[Literal['ONE_HOUR', 'ONE_DAY', 'SEVEN_DAYS', 'THIRTY_DAYS', 'ALL_TIME']],
}, total=False)

OpenseaCollectionDepthDefaultParams = TypedDict('OpenseaCollectionDepthDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionDepthTextResponseParams = TypedDict('OpenseaCollectionDepthTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionDepthStreamParams = TypedDict('OpenseaCollectionDepthStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionHoldersDefaultParams = TypedDict('OpenseaCollectionHoldersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionHoldersTextResponseParams = TypedDict('OpenseaCollectionHoldersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionHoldersStreamParams = TypedDict('OpenseaCollectionHoldersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionItemsDefaultParams = TypedDict('OpenseaCollectionItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_by': NotRequired[Literal['PRICE', 'LAST_SALE_DATE', 'RARITY', 'CREATED_DATE']],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
    'listed_only': NotRequired[bool],
    'traits': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_rarity': NotRequired[int],
    'max_rarity': NotRequired[int],
}, total=False)

OpenseaCollectionItemsTextResponseParams = TypedDict('OpenseaCollectionItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_by': NotRequired[Literal['PRICE', 'LAST_SALE_DATE', 'RARITY', 'CREATED_DATE']],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
    'listed_only': NotRequired[bool],
    'traits': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_rarity': NotRequired[int],
    'max_rarity': NotRequired[int],
}, total=False)

OpenseaCollectionItemsStreamParams = TypedDict('OpenseaCollectionItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_by': NotRequired[Literal['PRICE', 'LAST_SALE_DATE', 'RARITY', 'CREATED_DATE']],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
    'listed_only': NotRequired[bool],
    'traits': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_rarity': NotRequired[int],
    'max_rarity': NotRequired[int],
}, total=False)

OpenseaCollectionOffersDefaultParams = TypedDict('OpenseaCollectionOffersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionOffersTextResponseParams = TypedDict('OpenseaCollectionOffersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionOffersStreamParams = TypedDict('OpenseaCollectionOffersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionRarestItemsDefaultParams = TypedDict('OpenseaCollectionRarestItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionRarestItemsTextResponseParams = TypedDict('OpenseaCollectionRarestItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionRarestItemsStreamParams = TypedDict('OpenseaCollectionRarestItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionSearchItemsDefaultParams = TypedDict('OpenseaCollectionSearchItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaCollectionSearchItemsTextResponseParams = TypedDict('OpenseaCollectionSearchItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaCollectionSearchItemsStreamParams = TypedDict('OpenseaCollectionSearchItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaCollectionSocialProofDefaultParams = TypedDict('OpenseaCollectionSocialProofDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionSocialProofTextResponseParams = TypedDict('OpenseaCollectionSocialProofTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionSocialProofStreamParams = TypedDict('OpenseaCollectionSocialProofStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionTopSalesDefaultParams = TypedDict('OpenseaCollectionTopSalesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionTopSalesTextResponseParams = TypedDict('OpenseaCollectionTopSalesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionTopSalesStreamParams = TypedDict('OpenseaCollectionTopSalesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

OpenseaCollectionTraitOffersDefaultParams = TypedDict('OpenseaCollectionTraitOffersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionTraitOffersTextResponseParams = TypedDict('OpenseaCollectionTraitOffersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionTraitOffersStreamParams = TypedDict('OpenseaCollectionTraitOffersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaCollectionTraitsDefaultParams = TypedDict('OpenseaCollectionTraitsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaCollectionTraitsTextResponseParams = TypedDict('OpenseaCollectionTraitsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaCollectionTraitsStreamParams = TypedDict('OpenseaCollectionTraitsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaCollectionsDefaultParams = TypedDict('OpenseaCollectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slugs': Required[str],
}, total=False)

OpenseaCollectionsTextResponseParams = TypedDict('OpenseaCollectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slugs': Required[str],
}, total=False)

OpenseaCollectionsStreamParams = TypedDict('OpenseaCollectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slugs': Required[str],
}, total=False)

OpenseaDropsDefaultParams = TypedDict('OpenseaDropsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['UPCOMING', 'RECENTLY_MINTED']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaDropsTextResponseParams = TypedDict('OpenseaDropsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['UPCOMING', 'RECENTLY_MINTED']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaDropsStreamParams = TypedDict('OpenseaDropsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['UPCOMING', 'RECENTLY_MINTED']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaItemDefaultParams = TypedDict('OpenseaItemDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemTextResponseParams = TypedDict('OpenseaItemTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemStreamParams = TypedDict('OpenseaItemStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemActivityDefaultParams = TypedDict('OpenseaItemActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaItemActivityTextResponseParams = TypedDict('OpenseaItemActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaItemActivityStreamParams = TypedDict('OpenseaItemActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaItemChartDefaultParams = TypedDict('OpenseaItemChartDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemChartTextResponseParams = TypedDict('OpenseaItemChartTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemChartStreamParams = TypedDict('OpenseaItemChartStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemDepthDefaultParams = TypedDict('OpenseaItemDepthDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemDepthTextResponseParams = TypedDict('OpenseaItemDepthTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemDepthStreamParams = TypedDict('OpenseaItemDepthStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
}, total=False)

OpenseaItemListingsDefaultParams = TypedDict('OpenseaItemListingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaItemListingsTextResponseParams = TypedDict('OpenseaItemListingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaItemListingsStreamParams = TypedDict('OpenseaItemListingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaItemOffersDefaultParams = TypedDict('OpenseaItemOffersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaItemOffersTextResponseParams = TypedDict('OpenseaItemOffersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaItemOffersStreamParams = TypedDict('OpenseaItemOffersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaItemOwnersDefaultParams = TypedDict('OpenseaItemOwnersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaItemOwnersTextResponseParams = TypedDict('OpenseaItemOwnersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaItemOwnersStreamParams = TypedDict('OpenseaItemOwnersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
    'contract_address': Required[str],
    'token_id': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaMostWatchedDefaultParams = TypedDict('OpenseaMostWatchedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

OpenseaMostWatchedTextResponseParams = TypedDict('OpenseaMostWatchedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

OpenseaMostWatchedStreamParams = TypedDict('OpenseaMostWatchedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

OpenseaProfileDefaultParams = TypedDict('OpenseaProfileDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'identifier': Required[str],
}, total=False)

OpenseaProfileTextResponseParams = TypedDict('OpenseaProfileTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'identifier': Required[str],
}, total=False)

OpenseaProfileStreamParams = TypedDict('OpenseaProfileStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'identifier': Required[str],
}, total=False)

OpenseaProfileActivityDefaultParams = TypedDict('OpenseaProfileActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaProfileActivityTextResponseParams = TypedDict('OpenseaProfileActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaProfileActivityStreamParams = TypedDict('OpenseaProfileActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_types': NotRequired[Literal['SALE', 'LISTING', 'OFFER', 'TRANSFER', 'MINT', 'COLLECTION_OFFER', 'TRAIT_OFFER']],
}, total=False)

OpenseaProfileCollectionsDefaultParams = TypedDict('OpenseaProfileCollectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaProfileCollectionsTextResponseParams = TypedDict('OpenseaProfileCollectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaProfileCollectionsStreamParams = TypedDict('OpenseaProfileCollectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaProfileCreatedDefaultParams = TypedDict('OpenseaProfileCreatedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_by': NotRequired[Literal['VOLUME', 'ONE_DAY_VOLUME', 'FLOOR_PRICE', 'SALES']],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaProfileCreatedTextResponseParams = TypedDict('OpenseaProfileCreatedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_by': NotRequired[Literal['VOLUME', 'ONE_DAY_VOLUME', 'FLOOR_PRICE', 'SALES']],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaProfileCreatedStreamParams = TypedDict('OpenseaProfileCreatedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_by': NotRequired[Literal['VOLUME', 'ONE_DAY_VOLUME', 'FLOOR_PRICE', 'SALES']],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaProfileItemsDefaultParams = TypedDict('OpenseaProfileItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaProfileItemsTextResponseParams = TypedDict('OpenseaProfileItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaProfileItemsStreamParams = TypedDict('OpenseaProfileItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'identifier': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'sort_direction': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

OpenseaProfileSearchItemsDefaultParams = TypedDict('OpenseaProfileSearchItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'identifier': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaProfileSearchItemsTextResponseParams = TypedDict('OpenseaProfileSearchItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'identifier': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaProfileSearchItemsStreamParams = TypedDict('OpenseaProfileSearchItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'identifier': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaRankingsDefaultParams = TypedDict('OpenseaRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ranking': NotRequired[Literal['TOP', 'TRENDING', 'NEW']],
    'timeframe': NotRequired[Literal['ONE_HOUR', 'ONE_DAY', 'SEVEN_DAYS', 'THIRTY_DAYS', 'ALL_TIME']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaRankingsTextResponseParams = TypedDict('OpenseaRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ranking': NotRequired[Literal['TOP', 'TRENDING', 'NEW']],
    'timeframe': NotRequired[Literal['ONE_HOUR', 'ONE_DAY', 'SEVEN_DAYS', 'THIRTY_DAYS', 'ALL_TIME']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaRankingsStreamParams = TypedDict('OpenseaRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ranking': NotRequired[Literal['TOP', 'TRENDING', 'NEW']],
    'timeframe': NotRequired[Literal['ONE_HOUR', 'ONE_DAY', 'SEVEN_DAYS', 'THIRTY_DAYS', 'ALL_TIME']],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

OpenseaSearchCollectionsDefaultParams = TypedDict('OpenseaSearchCollectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaSearchCollectionsTextResponseParams = TypedDict('OpenseaSearchCollectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaSearchCollectionsStreamParams = TypedDict('OpenseaSearchCollectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

OpenseaTopMoversDefaultParams = TypedDict('OpenseaTopMoversDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

OpenseaTopMoversTextResponseParams = TypedDict('OpenseaTopMoversTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

OpenseaTopMoversStreamParams = TypedDict('OpenseaTopMoversStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)
