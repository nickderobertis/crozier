

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.judgment_result import JudgmentResult
from ..types.library_collection_response import LibraryCollectionResponse
from ..types.resource_card import ResourceCard
from ..types.saved_resource_list_response import SavedResourceListResponse
from ..types.saved_resource_response import SavedResourceResponse
from ..types.suggested_collection_response import SuggestedCollectionResponse
from .raw_client import AsyncRawSavedResourcesClient, RawSavedResourcesClient
from .types.save_resource_request_evaluation_data import SaveResourceRequestEvaluationData


OMIT = typing.cast(typing.Any, ...)


class SavedResourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSavedResourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSavedResourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSavedResourcesClient
        """
        return self._raw_client

    def list_saved_resources_endpoint(
        self, *, preset_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> SavedResourceListResponse:
        """
        List grouped saved resources in the library by collection.

        Parameters
        ----------
        preset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.list_saved_resources_endpoint()
        """
        _response = self._raw_client.list_saved_resources_endpoint(preset_id=preset_id, request_options=request_options)
        return _response.data

    def save_resource_endpoint(
        self,
        *,
        preset_id: str,
        search_query: str,
        resource: ResourceCard,
        evaluation_data: typing.Optional[SaveResourceRequestEvaluationData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SavedResourceResponse:
        """
        Save a single resource, auto-creating a collection if needed.

        Parameters
        ----------
        preset_id : str

        search_query : str

        resource : ResourceCard

        evaluation_data : typing.Optional[SaveResourceRequestEvaluationData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceResponse
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            ResourceCard,
            ResourceCardMetadata_Custom,
            ResourceCardSource,
            ResourceCardType,
        )

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.save_resource_endpoint(
            preset_id="preset_id",
            search_query="search_query",
            resource=ResourceCard(
                title="title",
                url="url",
                source=ResourceCardSource.DDGS,
                type=ResourceCardType.WEBPAGE,
                snippet="snippet",
                metadata=ResourceCardMetadata_Custom(
                    domain="domain",
                ),
            ),
        )
        """
        _response = self._raw_client.save_resource_endpoint(
            preset_id=preset_id,
            search_query=search_query,
            resource=resource,
            evaluation_data=evaluation_data,
            request_options=request_options,
        )
        return _response.data

    def get_suggested_collections_endpoint(
        self,
        *,
        search_query: str,
        preset_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SuggestedCollectionResponse]:
        """
        Get suggested public collections matching the search query via TF-IDF / FTS.

        Parameters
        ----------
        search_query : str

        preset_id : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SuggestedCollectionResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.get_suggested_collections_endpoint(
            search_query="search_query",
        )
        """
        _response = self._raw_client.get_suggested_collections_endpoint(
            search_query=search_query, preset_id=preset_id, limit=limit, request_options=request_options
        )
        return _response.data

    def create_collection_endpoint(
        self,
        *,
        preset_id: str,
        search_query: str,
        name: str,
        resources: typing.Sequence[ResourceCard],
        description: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        evaluation_data_list: typing.Optional[typing.Sequence[typing.Optional[JudgmentResult]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCollectionResponse:
        """
        Create a new collection from multiple resources.

        Parameters
        ----------
        preset_id : str

        search_query : str

        name : str

        resources : typing.Sequence[ResourceCard]

        description : typing.Optional[str]

        is_public : typing.Optional[bool]

        evaluation_data_list : typing.Optional[typing.Sequence[typing.Optional[JudgmentResult]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCollectionResponse
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            ResourceCard,
            ResourceCardMetadata_Custom,
            ResourceCardSource,
            ResourceCardType,
        )

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.create_collection_endpoint(
            preset_id="preset_id",
            search_query="search_query",
            name="name",
            resources=[
                ResourceCard(
                    title="title",
                    url="url",
                    source=ResourceCardSource.DDGS,
                    type=ResourceCardType.WEBPAGE,
                    snippet="snippet",
                    metadata=ResourceCardMetadata_Custom(
                        domain="domain",
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.create_collection_endpoint(
            preset_id=preset_id,
            search_query=search_query,
            name=name,
            resources=resources,
            description=description,
            is_public=is_public,
            evaluation_data_list=evaluation_data_list,
            request_options=request_options,
        )
        return _response.data

    def delete_collection_endpoint(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a library collection permanently.

        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.delete_collection_endpoint(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.delete_collection_endpoint(collection_id, request_options=request_options)
        return _response.data

    def update_collection_endpoint(
        self,
        collection_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCollectionResponse:
        """
        Update a collection (e.g. rename, make public).

        Parameters
        ----------
        collection_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_public : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCollectionResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.update_collection_endpoint(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.update_collection_endpoint(
            collection_id, name=name, description=description, is_public=is_public, request_options=request_options
        )
        return _response.data

    def clone_collection_endpoint(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryCollectionResponse:
        """
        Clone another user's public collection.

        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCollectionResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.clone_collection_endpoint(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.clone_collection_endpoint(collection_id, request_options=request_options)
        return _response.data

    def sync_cloned_collection_endpoint(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryCollectionResponse:
        """
        Sync a cloned collection with its original source.

        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCollectionResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.sync_cloned_collection_endpoint(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.sync_cloned_collection_endpoint(collection_id, request_options=request_options)
        return _response.data

    def save_resource_to_collection_endpoint(
        self,
        *,
        collection_id: str,
        resource: ResourceCard,
        evaluation_data: typing.Optional[JudgmentResult] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SavedResourceResponse:
        """
        Save a single resource to an existing collection.

        Parameters
        ----------
        collection_id : str

        resource : ResourceCard

        evaluation_data : typing.Optional[JudgmentResult]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceResponse
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            ResourceCard,
            ResourceCardMetadata_Custom,
            ResourceCardSource,
            ResourceCardType,
        )

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.save_resource_to_collection_endpoint(
            collection_id="collection_id",
            resource=ResourceCard(
                title="title",
                url="url",
                source=ResourceCardSource.DDGS,
                type=ResourceCardType.WEBPAGE,
                snippet="snippet",
                metadata=ResourceCardMetadata_Custom(
                    domain="domain",
                ),
            ),
        )
        """
        _response = self._raw_client.save_resource_to_collection_endpoint(
            collection_id=collection_id,
            resource=resource,
            evaluation_data=evaluation_data,
            request_options=request_options,
        )
        return _response.data

    def delete_saved_resource_endpoint(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a saved resource from library.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.delete_saved_resource_endpoint(
            id="id",
        )
        """
        _response = self._raw_client.delete_saved_resource_endpoint(id, request_options=request_options)
        return _response.data

    def add_custom_link_endpoint(
        self,
        *,
        preset_id: str,
        search_query: str,
        url: str,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SavedResourceResponse:
        """
        Add and scrape a custom link.

        Parameters
        ----------
        preset_id : str

        search_query : str

        url : str

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.add_custom_link_endpoint(
            preset_id="preset_id",
            search_query="search_query",
            url="url",
        )
        """
        _response = self._raw_client.add_custom_link_endpoint(
            preset_id=preset_id, search_query=search_query, url=url, title=title, request_options=request_options
        )
        return _response.data

    def evaluate_single_stream_endpoint(
        self, *, saved_resource_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Stream single resource evaluation progress as SSE events.

        Parameters
        ----------
        saved_resource_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.evaluate_single_stream_endpoint(
            saved_resource_id="saved_resource_id",
        )
        """
        _response = self._raw_client.evaluate_single_stream_endpoint(
            saved_resource_id=saved_resource_id, request_options=request_options
        )
        return _response.data

    def evaluate_stream_endpoint(
        self, *, preset_id: str, search_query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Stream evaluation progress as SSE events.

        Parameters
        ----------
        preset_id : str

        search_query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.evaluate_stream_endpoint(
            preset_id="preset_id",
            search_query="search_query",
        )
        """
        _response = self._raw_client.evaluate_stream_endpoint(
            preset_id=preset_id, search_query=search_query, request_options=request_options
        )
        return _response.data

    def evaluate_saved_resources_endpoint(
        self, *, preset_id: str, search_query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Batch evaluate unevaluated library resources within a preset+query group.

        Parameters
        ----------
        preset_id : str

        search_query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.evaluate_saved_resources_endpoint(
            preset_id="preset_id",
            search_query="search_query",
        )
        """
        _response = self._raw_client.evaluate_saved_resources_endpoint(
            preset_id=preset_id, search_query=search_query, request_options=request_options
        )
        return _response.data

    def evaluate_single_resource_endpoint(
        self, *, saved_resource_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SavedResourceResponse:
        """
        Evaluate a single saved resource.

        Parameters
        ----------
        saved_resource_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.saved_resources.evaluate_single_resource_endpoint(
            saved_resource_id="saved_resource_id",
        )
        """
        _response = self._raw_client.evaluate_single_resource_endpoint(
            saved_resource_id=saved_resource_id, request_options=request_options
        )
        return _response.data


class AsyncSavedResourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSavedResourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSavedResourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSavedResourcesClient
        """
        return self._raw_client

    async def list_saved_resources_endpoint(
        self, *, preset_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> SavedResourceListResponse:
        """
        List grouped saved resources in the library by collection.

        Parameters
        ----------
        preset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.list_saved_resources_endpoint()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_saved_resources_endpoint(
            preset_id=preset_id, request_options=request_options
        )
        return _response.data

    async def save_resource_endpoint(
        self,
        *,
        preset_id: str,
        search_query: str,
        resource: ResourceCard,
        evaluation_data: typing.Optional[SaveResourceRequestEvaluationData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SavedResourceResponse:
        """
        Save a single resource, auto-creating a collection if needed.

        Parameters
        ----------
        preset_id : str

        search_query : str

        resource : ResourceCard

        evaluation_data : typing.Optional[SaveResourceRequestEvaluationData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ResourceCard,
            ResourceCardMetadata_Custom,
            ResourceCardSource,
            ResourceCardType,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.save_resource_endpoint(
                preset_id="preset_id",
                search_query="search_query",
                resource=ResourceCard(
                    title="title",
                    url="url",
                    source=ResourceCardSource.DDGS,
                    type=ResourceCardType.WEBPAGE,
                    snippet="snippet",
                    metadata=ResourceCardMetadata_Custom(
                        domain="domain",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_resource_endpoint(
            preset_id=preset_id,
            search_query=search_query,
            resource=resource,
            evaluation_data=evaluation_data,
            request_options=request_options,
        )
        return _response.data

    async def get_suggested_collections_endpoint(
        self,
        *,
        search_query: str,
        preset_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SuggestedCollectionResponse]:
        """
        Get suggested public collections matching the search query via TF-IDF / FTS.

        Parameters
        ----------
        search_query : str

        preset_id : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SuggestedCollectionResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.get_suggested_collections_endpoint(
                search_query="search_query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_suggested_collections_endpoint(
            search_query=search_query, preset_id=preset_id, limit=limit, request_options=request_options
        )
        return _response.data

    async def create_collection_endpoint(
        self,
        *,
        preset_id: str,
        search_query: str,
        name: str,
        resources: typing.Sequence[ResourceCard],
        description: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        evaluation_data_list: typing.Optional[typing.Sequence[typing.Optional[JudgmentResult]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCollectionResponse:
        """
        Create a new collection from multiple resources.

        Parameters
        ----------
        preset_id : str

        search_query : str

        name : str

        resources : typing.Sequence[ResourceCard]

        description : typing.Optional[str]

        is_public : typing.Optional[bool]

        evaluation_data_list : typing.Optional[typing.Sequence[typing.Optional[JudgmentResult]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCollectionResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ResourceCard,
            ResourceCardMetadata_Custom,
            ResourceCardSource,
            ResourceCardType,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.create_collection_endpoint(
                preset_id="preset_id",
                search_query="search_query",
                name="name",
                resources=[
                    ResourceCard(
                        title="title",
                        url="url",
                        source=ResourceCardSource.DDGS,
                        type=ResourceCardType.WEBPAGE,
                        snippet="snippet",
                        metadata=ResourceCardMetadata_Custom(
                            domain="domain",
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_collection_endpoint(
            preset_id=preset_id,
            search_query=search_query,
            name=name,
            resources=resources,
            description=description,
            is_public=is_public,
            evaluation_data_list=evaluation_data_list,
            request_options=request_options,
        )
        return _response.data

    async def delete_collection_endpoint(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a library collection permanently.

        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.delete_collection_endpoint(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_collection_endpoint(collection_id, request_options=request_options)
        return _response.data

    async def update_collection_endpoint(
        self,
        collection_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LibraryCollectionResponse:
        """
        Update a collection (e.g. rename, make public).

        Parameters
        ----------
        collection_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_public : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCollectionResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.update_collection_endpoint(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_collection_endpoint(
            collection_id, name=name, description=description, is_public=is_public, request_options=request_options
        )
        return _response.data

    async def clone_collection_endpoint(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryCollectionResponse:
        """
        Clone another user's public collection.

        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCollectionResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.clone_collection_endpoint(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clone_collection_endpoint(collection_id, request_options=request_options)
        return _response.data

    async def sync_cloned_collection_endpoint(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryCollectionResponse:
        """
        Sync a cloned collection with its original source.

        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryCollectionResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.sync_cloned_collection_endpoint(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_cloned_collection_endpoint(
            collection_id, request_options=request_options
        )
        return _response.data

    async def save_resource_to_collection_endpoint(
        self,
        *,
        collection_id: str,
        resource: ResourceCard,
        evaluation_data: typing.Optional[JudgmentResult] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SavedResourceResponse:
        """
        Save a single resource to an existing collection.

        Parameters
        ----------
        collection_id : str

        resource : ResourceCard

        evaluation_data : typing.Optional[JudgmentResult]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ResourceCard,
            ResourceCardMetadata_Custom,
            ResourceCardSource,
            ResourceCardType,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.save_resource_to_collection_endpoint(
                collection_id="collection_id",
                resource=ResourceCard(
                    title="title",
                    url="url",
                    source=ResourceCardSource.DDGS,
                    type=ResourceCardType.WEBPAGE,
                    snippet="snippet",
                    metadata=ResourceCardMetadata_Custom(
                        domain="domain",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_resource_to_collection_endpoint(
            collection_id=collection_id,
            resource=resource,
            evaluation_data=evaluation_data,
            request_options=request_options,
        )
        return _response.data

    async def delete_saved_resource_endpoint(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a saved resource from library.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.delete_saved_resource_endpoint(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_saved_resource_endpoint(id, request_options=request_options)
        return _response.data

    async def add_custom_link_endpoint(
        self,
        *,
        preset_id: str,
        search_query: str,
        url: str,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SavedResourceResponse:
        """
        Add and scrape a custom link.

        Parameters
        ----------
        preset_id : str

        search_query : str

        url : str

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.add_custom_link_endpoint(
                preset_id="preset_id",
                search_query="search_query",
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_custom_link_endpoint(
            preset_id=preset_id, search_query=search_query, url=url, title=title, request_options=request_options
        )
        return _response.data

    async def evaluate_single_stream_endpoint(
        self, *, saved_resource_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Stream single resource evaluation progress as SSE events.

        Parameters
        ----------
        saved_resource_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.evaluate_single_stream_endpoint(
                saved_resource_id="saved_resource_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.evaluate_single_stream_endpoint(
            saved_resource_id=saved_resource_id, request_options=request_options
        )
        return _response.data

    async def evaluate_stream_endpoint(
        self, *, preset_id: str, search_query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Stream evaluation progress as SSE events.

        Parameters
        ----------
        preset_id : str

        search_query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.evaluate_stream_endpoint(
                preset_id="preset_id",
                search_query="search_query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.evaluate_stream_endpoint(
            preset_id=preset_id, search_query=search_query, request_options=request_options
        )
        return _response.data

    async def evaluate_saved_resources_endpoint(
        self, *, preset_id: str, search_query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Batch evaluate unevaluated library resources within a preset+query group.

        Parameters
        ----------
        preset_id : str

        search_query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.evaluate_saved_resources_endpoint(
                preset_id="preset_id",
                search_query="search_query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.evaluate_saved_resources_endpoint(
            preset_id=preset_id, search_query=search_query, request_options=request_options
        )
        return _response.data

    async def evaluate_single_resource_endpoint(
        self, *, saved_resource_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SavedResourceResponse:
        """
        Evaluate a single saved resource.

        Parameters
        ----------
        saved_resource_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedResourceResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.saved_resources.evaluate_single_resource_endpoint(
                saved_resource_id="saved_resource_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.evaluate_single_resource_endpoint(
            saved_resource_id=saved_resource_id, request_options=request_options
        )
        return _response.data
