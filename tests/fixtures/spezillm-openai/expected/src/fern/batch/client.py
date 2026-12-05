

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.batch import Batch
from ..types.list_batches_response import ListBatchesResponse
from ..types.metadata import Metadata
from .raw_client import AsyncRawBatchClient, RawBatchClient
from .types.create_batch_request_completion_window import CreateBatchRequestCompletionWindow
from .types.create_batch_request_endpoint import CreateBatchRequestEndpoint


OMIT = typing.cast(typing.Any, ...)


class BatchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBatchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBatchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBatchClient
        """
        return self._raw_client

    def list_batches(
        self,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListBatchesResponse:
        """
        Parameters
        ----------
        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListBatchesResponse
            Batch listed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.batch.list_batches()
        """
        _response = self._raw_client.list_batches(after=after, limit=limit, request_options=request_options)
        return _response.data

    def create_batch(
        self,
        *,
        input_file_id: str,
        endpoint: CreateBatchRequestEndpoint,
        completion_window: CreateBatchRequestCompletionWindow,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Batch:
        """
        Parameters
        ----------
        input_file_id : str
            The ID of an uploaded file that contains requests for the new batch.

            See [upload file](/docs/api-reference/files/create) for how to upload a file.

            Your input file must be formatted as a [JSONL file](/docs/api-reference/batch/request-input), and must be uploaded with the purpose `batch`. The file can contain up to 50,000 requests, and can be up to 200 MB in size.

        endpoint : CreateBatchRequestEndpoint
            The endpoint to be used for all requests in the batch. Currently `/v1/chat/completions`, `/v1/embeddings`, and `/v1/completions` are supported. Note that `/v1/embeddings` batches are also restricted to a maximum of 50,000 embedding inputs across all requests in the batch.

        completion_window : CreateBatchRequestCompletionWindow
            The time frame within which the batch should be processed. Currently only `24h` is supported.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Batch
            Batch created successfully.

        Examples
        --------
        from fern.batch import (
            CreateBatchRequestCompletionWindow,
            CreateBatchRequestEndpoint,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.batch.create_batch(
            input_file_id="input_file_id",
            endpoint=CreateBatchRequestEndpoint.V1CHAT_COMPLETIONS,
            completion_window=CreateBatchRequestCompletionWindow.TWENTY_FOUR_H,
        )
        """
        _response = self._raw_client.create_batch(
            input_file_id=input_file_id,
            endpoint=endpoint,
            completion_window=completion_window,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def retrieve_batch(self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Batch:
        """
        Parameters
        ----------
        batch_id : str
            The ID of the batch to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Batch
            Batch retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.batch.retrieve_batch(
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.retrieve_batch(batch_id, request_options=request_options)
        return _response.data

    def cancel_batch(self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Batch:
        """
        Parameters
        ----------
        batch_id : str
            The ID of the batch to cancel.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Batch
            Batch is cancelling. Returns the cancelling batch's details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.batch.cancel_batch(
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.cancel_batch(batch_id, request_options=request_options)
        return _response.data


class AsyncBatchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBatchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBatchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBatchClient
        """
        return self._raw_client

    async def list_batches(
        self,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListBatchesResponse:
        """
        Parameters
        ----------
        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListBatchesResponse
            Batch listed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.batch.list_batches()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_batches(after=after, limit=limit, request_options=request_options)
        return _response.data

    async def create_batch(
        self,
        *,
        input_file_id: str,
        endpoint: CreateBatchRequestEndpoint,
        completion_window: CreateBatchRequestCompletionWindow,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Batch:
        """
        Parameters
        ----------
        input_file_id : str
            The ID of an uploaded file that contains requests for the new batch.

            See [upload file](/docs/api-reference/files/create) for how to upload a file.

            Your input file must be formatted as a [JSONL file](/docs/api-reference/batch/request-input), and must be uploaded with the purpose `batch`. The file can contain up to 50,000 requests, and can be up to 200 MB in size.

        endpoint : CreateBatchRequestEndpoint
            The endpoint to be used for all requests in the batch. Currently `/v1/chat/completions`, `/v1/embeddings`, and `/v1/completions` are supported. Note that `/v1/embeddings` batches are also restricted to a maximum of 50,000 embedding inputs across all requests in the batch.

        completion_window : CreateBatchRequestCompletionWindow
            The time frame within which the batch should be processed. Currently only `24h` is supported.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Batch
            Batch created successfully.

        Examples
        --------
        import asyncio

        from fern.batch import (
            CreateBatchRequestCompletionWindow,
            CreateBatchRequestEndpoint,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.batch.create_batch(
                input_file_id="input_file_id",
                endpoint=CreateBatchRequestEndpoint.V1CHAT_COMPLETIONS,
                completion_window=CreateBatchRequestCompletionWindow.TWENTY_FOUR_H,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_batch(
            input_file_id=input_file_id,
            endpoint=endpoint,
            completion_window=completion_window,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_batch(self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Batch:
        """
        Parameters
        ----------
        batch_id : str
            The ID of the batch to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Batch
            Batch retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.batch.retrieve_batch(
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_batch(batch_id, request_options=request_options)
        return _response.data

    async def cancel_batch(self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Batch:
        """
        Parameters
        ----------
        batch_id : str
            The ID of the batch to cancel.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Batch
            Batch is cancelling. Returns the cancelling batch's details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.batch.cancel_batch(
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_batch(batch_id, request_options=request_options)
        return _response.data
