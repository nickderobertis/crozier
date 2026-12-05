

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.chunking_strategy_request_param import ChunkingStrategyRequestParam
from ..types.delete_vector_store_file_response import DeleteVectorStoreFileResponse
from ..types.delete_vector_store_response import DeleteVectorStoreResponse
from ..types.list_vector_store_files_response import ListVectorStoreFilesResponse
from ..types.list_vector_stores_response import ListVectorStoresResponse
from ..types.metadata import Metadata
from ..types.vector_store_expiration_after import VectorStoreExpirationAfter
from ..types.vector_store_file_batch_object import VectorStoreFileBatchObject
from ..types.vector_store_file_object import VectorStoreFileObject
from ..types.vector_store_object import VectorStoreObject
from .raw_client import AsyncRawVectorStoresClient, RawVectorStoresClient
from .types.create_vector_store_request_chunking_strategy import CreateVectorStoreRequestChunkingStrategy
from .types.list_files_in_vector_store_batch_request_filter import ListFilesInVectorStoreBatchRequestFilter
from .types.list_files_in_vector_store_batch_request_order import ListFilesInVectorStoreBatchRequestOrder
from .types.list_vector_store_files_request_filter import ListVectorStoreFilesRequestFilter
from .types.list_vector_store_files_request_order import ListVectorStoreFilesRequestOrder
from .types.list_vector_stores_request_order import ListVectorStoresRequestOrder
from .types.update_vector_store_request_expires_after import UpdateVectorStoreRequestExpiresAfter


OMIT = typing.cast(typing.Any, ...)


class VectorStoresClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVectorStoresClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVectorStoresClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVectorStoresClient
        """
        return self._raw_client

    def list_vector_stores(
        self,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListVectorStoresRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListVectorStoresResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListVectorStoresRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListVectorStoresResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.list_vector_stores()
        """
        _response = self._raw_client.list_vector_stores(
            limit=limit, order=order, after=after, before=before, request_options=request_options
        )
        return _response.data

    def create_vector_store(
        self,
        *,
        file_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        expires_after: typing.Optional[VectorStoreExpirationAfter] = OMIT,
        chunking_strategy: typing.Optional[CreateVectorStoreRequestChunkingStrategy] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorStoreObject:
        """
        Parameters
        ----------
        file_ids : typing.Optional[typing.Sequence[str]]
            A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.

        name : typing.Optional[str]
            The name of the vector store.

        expires_after : typing.Optional[VectorStoreExpirationAfter]

        chunking_strategy : typing.Optional[CreateVectorStoreRequestChunkingStrategy]
            The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy. Only applicable if `file_ids` is non-empty.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.create_vector_store()
        """
        _response = self._raw_client.create_vector_store(
            file_ids=file_ids,
            name=name,
            expires_after=expires_after,
            chunking_strategy=chunking_strategy,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def get_vector_store(
        self, vector_store_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VectorStoreObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.get_vector_store(
            vector_store_id="vector_store_id",
        )
        """
        _response = self._raw_client.get_vector_store(vector_store_id, request_options=request_options)
        return _response.data

    def modify_vector_store(
        self,
        vector_store_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        expires_after: typing.Optional[UpdateVectorStoreRequestExpiresAfter] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorStoreObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to modify.

        name : typing.Optional[str]
            The name of the vector store.

        expires_after : typing.Optional[UpdateVectorStoreRequestExpiresAfter]
            The expiration policy for a vector store.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.modify_vector_store(
            vector_store_id="vector_store_id",
        )
        """
        _response = self._raw_client.modify_vector_store(
            vector_store_id, name=name, expires_after=expires_after, metadata=metadata, request_options=request_options
        )
        return _response.data

    def delete_vector_store(
        self, vector_store_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteVectorStoreResponse:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteVectorStoreResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.delete_vector_store(
            vector_store_id="vector_store_id",
        )
        """
        _response = self._raw_client.delete_vector_store(vector_store_id, request_options=request_options)
        return _response.data

    def create_vector_store_file_batch(
        self,
        vector_store_id: str,
        *,
        file_ids: typing.Sequence[str],
        chunking_strategy: typing.Optional[ChunkingStrategyRequestParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorStoreFileBatchObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store for which to create a File Batch.

        file_ids : typing.Sequence[str]
            A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.

        chunking_strategy : typing.Optional[ChunkingStrategyRequestParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileBatchObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.create_vector_store_file_batch(
            vector_store_id="vs_abc123",
            file_ids=["file_ids"],
        )
        """
        _response = self._raw_client.create_vector_store_file_batch(
            vector_store_id, file_ids=file_ids, chunking_strategy=chunking_strategy, request_options=request_options
        )
        return _response.data

    def get_vector_store_file_batch(
        self, vector_store_id: str, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VectorStoreFileBatchObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file batch belongs to.

        batch_id : str
            The ID of the file batch being retrieved.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileBatchObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.get_vector_store_file_batch(
            vector_store_id="vs_abc123",
            batch_id="vsfb_abc123",
        )
        """
        _response = self._raw_client.get_vector_store_file_batch(
            vector_store_id, batch_id, request_options=request_options
        )
        return _response.data

    def cancel_vector_store_file_batch(
        self, vector_store_id: str, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VectorStoreFileBatchObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file batch belongs to.

        batch_id : str
            The ID of the file batch to cancel.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileBatchObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.cancel_vector_store_file_batch(
            vector_store_id="vector_store_id",
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.cancel_vector_store_file_batch(
            vector_store_id, batch_id, request_options=request_options
        )
        return _response.data

    def list_files_in_vector_store_batch(
        self,
        vector_store_id: str,
        batch_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListFilesInVectorStoreBatchRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        filter: typing.Optional[ListFilesInVectorStoreBatchRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListVectorStoreFilesResponse:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the files belong to.

        batch_id : str
            The ID of the file batch that the files belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListFilesInVectorStoreBatchRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        filter : typing.Optional[ListFilesInVectorStoreBatchRequestFilter]
            Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListVectorStoreFilesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.list_files_in_vector_store_batch(
            vector_store_id="vector_store_id",
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.list_files_in_vector_store_batch(
            vector_store_id,
            batch_id,
            limit=limit,
            order=order,
            after=after,
            before=before,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    def list_vector_store_files(
        self,
        vector_store_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListVectorStoreFilesRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        filter: typing.Optional[ListVectorStoreFilesRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListVectorStoreFilesResponse:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the files belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListVectorStoreFilesRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        filter : typing.Optional[ListVectorStoreFilesRequestFilter]
            Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListVectorStoreFilesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.list_vector_store_files(
            vector_store_id="vector_store_id",
        )
        """
        _response = self._raw_client.list_vector_store_files(
            vector_store_id,
            limit=limit,
            order=order,
            after=after,
            before=before,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    def create_vector_store_file(
        self,
        vector_store_id: str,
        *,
        file_id: str,
        chunking_strategy: typing.Optional[ChunkingStrategyRequestParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorStoreFileObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store for which to create a File.

        file_id : str
            A [File](/docs/api-reference/files) ID that the vector store should use. Useful for tools like `file_search` that can access files.

        chunking_strategy : typing.Optional[ChunkingStrategyRequestParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.create_vector_store_file(
            vector_store_id="vs_abc123",
            file_id="file_id",
        )
        """
        _response = self._raw_client.create_vector_store_file(
            vector_store_id, file_id=file_id, chunking_strategy=chunking_strategy, request_options=request_options
        )
        return _response.data

    def get_vector_store_file(
        self, vector_store_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VectorStoreFileObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file belongs to.

        file_id : str
            The ID of the file being retrieved.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.get_vector_store_file(
            vector_store_id="vs_abc123",
            file_id="file-abc123",
        )
        """
        _response = self._raw_client.get_vector_store_file(vector_store_id, file_id, request_options=request_options)
        return _response.data

    def delete_vector_store_file(
        self, vector_store_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteVectorStoreFileResponse:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file belongs to.

        file_id : str
            The ID of the file to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteVectorStoreFileResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.vector_stores.delete_vector_store_file(
            vector_store_id="vector_store_id",
            file_id="file_id",
        )
        """
        _response = self._raw_client.delete_vector_store_file(vector_store_id, file_id, request_options=request_options)
        return _response.data


class AsyncVectorStoresClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVectorStoresClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVectorStoresClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVectorStoresClient
        """
        return self._raw_client

    async def list_vector_stores(
        self,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListVectorStoresRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListVectorStoresResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListVectorStoresRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListVectorStoresResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.list_vector_stores()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_vector_stores(
            limit=limit, order=order, after=after, before=before, request_options=request_options
        )
        return _response.data

    async def create_vector_store(
        self,
        *,
        file_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        expires_after: typing.Optional[VectorStoreExpirationAfter] = OMIT,
        chunking_strategy: typing.Optional[CreateVectorStoreRequestChunkingStrategy] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorStoreObject:
        """
        Parameters
        ----------
        file_ids : typing.Optional[typing.Sequence[str]]
            A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.

        name : typing.Optional[str]
            The name of the vector store.

        expires_after : typing.Optional[VectorStoreExpirationAfter]

        chunking_strategy : typing.Optional[CreateVectorStoreRequestChunkingStrategy]
            The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy. Only applicable if `file_ids` is non-empty.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.create_vector_store()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_vector_store(
            file_ids=file_ids,
            name=name,
            expires_after=expires_after,
            chunking_strategy=chunking_strategy,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def get_vector_store(
        self, vector_store_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VectorStoreObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.get_vector_store(
                vector_store_id="vector_store_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vector_store(vector_store_id, request_options=request_options)
        return _response.data

    async def modify_vector_store(
        self,
        vector_store_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        expires_after: typing.Optional[UpdateVectorStoreRequestExpiresAfter] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorStoreObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to modify.

        name : typing.Optional[str]
            The name of the vector store.

        expires_after : typing.Optional[UpdateVectorStoreRequestExpiresAfter]
            The expiration policy for a vector store.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.modify_vector_store(
                vector_store_id="vector_store_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_vector_store(
            vector_store_id, name=name, expires_after=expires_after, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def delete_vector_store(
        self, vector_store_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteVectorStoreResponse:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteVectorStoreResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.delete_vector_store(
                vector_store_id="vector_store_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vector_store(vector_store_id, request_options=request_options)
        return _response.data

    async def create_vector_store_file_batch(
        self,
        vector_store_id: str,
        *,
        file_ids: typing.Sequence[str],
        chunking_strategy: typing.Optional[ChunkingStrategyRequestParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorStoreFileBatchObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store for which to create a File Batch.

        file_ids : typing.Sequence[str]
            A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.

        chunking_strategy : typing.Optional[ChunkingStrategyRequestParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileBatchObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.create_vector_store_file_batch(
                vector_store_id="vs_abc123",
                file_ids=["file_ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_vector_store_file_batch(
            vector_store_id, file_ids=file_ids, chunking_strategy=chunking_strategy, request_options=request_options
        )
        return _response.data

    async def get_vector_store_file_batch(
        self, vector_store_id: str, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VectorStoreFileBatchObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file batch belongs to.

        batch_id : str
            The ID of the file batch being retrieved.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileBatchObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.get_vector_store_file_batch(
                vector_store_id="vs_abc123",
                batch_id="vsfb_abc123",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vector_store_file_batch(
            vector_store_id, batch_id, request_options=request_options
        )
        return _response.data

    async def cancel_vector_store_file_batch(
        self, vector_store_id: str, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VectorStoreFileBatchObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file batch belongs to.

        batch_id : str
            The ID of the file batch to cancel.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileBatchObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.cancel_vector_store_file_batch(
                vector_store_id="vector_store_id",
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_vector_store_file_batch(
            vector_store_id, batch_id, request_options=request_options
        )
        return _response.data

    async def list_files_in_vector_store_batch(
        self,
        vector_store_id: str,
        batch_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListFilesInVectorStoreBatchRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        filter: typing.Optional[ListFilesInVectorStoreBatchRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListVectorStoreFilesResponse:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the files belong to.

        batch_id : str
            The ID of the file batch that the files belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListFilesInVectorStoreBatchRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        filter : typing.Optional[ListFilesInVectorStoreBatchRequestFilter]
            Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListVectorStoreFilesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.list_files_in_vector_store_batch(
                vector_store_id="vector_store_id",
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_files_in_vector_store_batch(
            vector_store_id,
            batch_id,
            limit=limit,
            order=order,
            after=after,
            before=before,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    async def list_vector_store_files(
        self,
        vector_store_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListVectorStoreFilesRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        filter: typing.Optional[ListVectorStoreFilesRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListVectorStoreFilesResponse:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the files belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListVectorStoreFilesRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        filter : typing.Optional[ListVectorStoreFilesRequestFilter]
            Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListVectorStoreFilesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.list_vector_store_files(
                vector_store_id="vector_store_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_vector_store_files(
            vector_store_id,
            limit=limit,
            order=order,
            after=after,
            before=before,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    async def create_vector_store_file(
        self,
        vector_store_id: str,
        *,
        file_id: str,
        chunking_strategy: typing.Optional[ChunkingStrategyRequestParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorStoreFileObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store for which to create a File.

        file_id : str
            A [File](/docs/api-reference/files) ID that the vector store should use. Useful for tools like `file_search` that can access files.

        chunking_strategy : typing.Optional[ChunkingStrategyRequestParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.create_vector_store_file(
                vector_store_id="vs_abc123",
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_vector_store_file(
            vector_store_id, file_id=file_id, chunking_strategy=chunking_strategy, request_options=request_options
        )
        return _response.data

    async def get_vector_store_file(
        self, vector_store_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VectorStoreFileObject:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file belongs to.

        file_id : str
            The ID of the file being retrieved.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VectorStoreFileObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.get_vector_store_file(
                vector_store_id="vs_abc123",
                file_id="file-abc123",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vector_store_file(
            vector_store_id, file_id, request_options=request_options
        )
        return _response.data

    async def delete_vector_store_file(
        self, vector_store_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteVectorStoreFileResponse:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file belongs to.

        file_id : str
            The ID of the file to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteVectorStoreFileResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vector_stores.delete_vector_store_file(
                vector_store_id="vector_store_id",
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vector_store_file(
            vector_store_id, file_id, request_options=request_options
        )
        return _response.data
