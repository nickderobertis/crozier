

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.batch_delete_response import BatchDeleteResponse
from .raw_client import AsyncRawBatchOperationsClient, RawBatchOperationsClient


OMIT = typing.cast(typing.Any, ...)


class BatchOperationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBatchOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBatchOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBatchOperationsClient
        """
        return self._raw_client

    def batch_delete_projects(
        self, *, ids: typing.Sequence[int], request_options: typing.Optional[RequestOptions] = None
    ) -> BatchDeleteResponse:
        """
        Delete multiple projects in a single operation.

        Parameters
        ----------
        ids : typing.Sequence[int]
            List of IDs to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchDeleteResponse
            Batch delete completed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.batch_operations.batch_delete_projects(
            ids=[1],
        )
        """
        _response = self._raw_client.batch_delete_projects(ids=ids, request_options=request_options)
        return _response.data


class AsyncBatchOperationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBatchOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBatchOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBatchOperationsClient
        """
        return self._raw_client

    async def batch_delete_projects(
        self, *, ids: typing.Sequence[int], request_options: typing.Optional[RequestOptions] = None
    ) -> BatchDeleteResponse:
        """
        Delete multiple projects in a single operation.

        Parameters
        ----------
        ids : typing.Sequence[int]
            List of IDs to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchDeleteResponse
            Batch delete completed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.batch_operations.batch_delete_projects(
                ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_delete_projects(ids=ids, request_options=request_options)
        return _response.data
