

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawBatchesClient, RawBatchesClient
from .types.expiry_expire_after import ExpiryExpireAfter


OMIT = typing.cast(typing.Any, ...)


class BatchesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBatchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBatchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBatchesClient
        """
        return self._raw_client

    def expire_batch(
        self, batch_id: str, *, expire_after: ExpiryExpireAfter, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        batch_id : str

        expire_after : ExpiryExpireAfter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Updated.

        Examples
        --------
        from fern.batches import ExpiryExpireAfterOne

        from fern import FernApi

        client = FernApi()
        client.batches.expire_batch(
            batch_id="batchId",
            expire_after=ExpiryExpireAfterOne.NOW,
        )
        """
        _response = self._raw_client.expire_batch(batch_id, expire_after=expire_after, request_options=request_options)
        return _response.data


class AsyncBatchesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBatchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBatchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBatchesClient
        """
        return self._raw_client

    async def expire_batch(
        self, batch_id: str, *, expire_after: ExpiryExpireAfter, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        batch_id : str

        expire_after : ExpiryExpireAfter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Updated.

        Examples
        --------
        import asyncio

        from fern.batches import ExpiryExpireAfterOne

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.batches.expire_batch(
                batch_id="batchId",
                expire_after=ExpiryExpireAfterOne.NOW,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.expire_batch(
            batch_id, expire_after=expire_after, request_options=request_options
        )
        return _response.data
