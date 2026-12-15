"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class OpenSeaClient(CrawloraClient):
    """Synchronous OpenSea API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-opensea-python/0.1.0')
        super().__init__(*args, **kwargs)

    def activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def chains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-chains', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_best_deals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-best-deals', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-chart', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_depth(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-depth', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_holders(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-holders', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_rarest_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-rarest-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_search_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-search-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_social_proof(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-social-proof', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_top_sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-top-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_trait_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-trait-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_traits(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collection-traits', params, response_type=response_type, timeout=timeout, headers=headers)

    def collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    def drops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-drops', params, response_type=response_type, timeout=timeout, headers=headers)

    def item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def item_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-item-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def item_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-item-chart', params, response_type=response_type, timeout=timeout, headers=headers)

    def item_depth(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-item-depth', params, response_type=response_type, timeout=timeout, headers=headers)

    def item_listings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-item-listings', params, response_type=response_type, timeout=timeout, headers=headers)

    def item_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-item-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    def item_owners(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-item-owners', params, response_type=response_type, timeout=timeout, headers=headers)

    def most_watched(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-most-watched', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-profile', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-profile-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile_collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-profile-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile_created(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-profile-created', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-profile-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile_search_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-profile-search-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    def search_collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-search-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    def top_movers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('opensea-top-movers', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncOpenSeaClient(AsyncCrawloraClient):
    """Asynchronous OpenSea API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-opensea-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-chains', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_best_deals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-best-deals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-chart', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_depth(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-depth', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_holders(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-holders', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_rarest_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-rarest-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_search_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-search-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_social_proof(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-social-proof', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_top_sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-top-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_trait_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-trait-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_traits(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collection-traits', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    async def drops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-drops', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-item-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-item-chart', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item_depth(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-item-depth', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item_listings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-item-listings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-item-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item_owners(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-item-owners', params, response_type=response_type, timeout=timeout, headers=headers)

    async def most_watched(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-most-watched', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-profile', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-profile-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile_collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-profile-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile_created(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-profile-created', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-profile-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile_search_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-profile-search-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search_collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-search-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    async def top_movers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('opensea-top-movers', params, response_type=response_type, timeout=timeout, headers=headers)
