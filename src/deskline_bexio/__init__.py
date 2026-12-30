"""Deskline Bexio SDK for Python.

Sync and async clients, zero runtime dependencies, Python 3.9 or
later. See the package README for examples.
"""

from .client import RESOURCES, DesklineBexioClient, BoundBexioConsumer, __version__
from .async_client import AsyncBoundBexioConsumer, AsyncDesklineBexioClient
from .errors import APIConnectionError, APIConnectionTimeoutError, DesklineError
from .webhooks import verify_webhook_signature

__all__ = [
    "RESOURCES",
    "AsyncBoundBexioConsumer",
    "AsyncDesklineBexioClient",
    "BoundBexioConsumer",
    "DesklineBexioClient",
    "APIConnectionError",
    "APIConnectionTimeoutError",
    "DesklineError",
    "__version__",
    "verify_webhook_signature",
]
