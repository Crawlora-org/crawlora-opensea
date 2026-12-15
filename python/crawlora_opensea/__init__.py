"""Typed OpenSea client for the Crawlora hosted API."""

from .platform import OpenSeaClient, AsyncOpenSeaClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = OpenSeaClient
AsyncClient = AsyncOpenSeaClient
__version__ = '0.1.0'
DISPLAY_NAME = 'OpenSea'
PLATFORM = 'opensea'
CONTRACT_REVISION = 'sha256:8602d73557d0087f51093ffd1eee7ac495e75c003cc39877f6ec92f593021225'

__all__ = [
    "OpenSeaClient", "AsyncOpenSeaClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
