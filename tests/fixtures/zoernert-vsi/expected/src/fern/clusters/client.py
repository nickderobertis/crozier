

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawClustersClient, RawClustersClient
from .types.delete_clusters_collections_id_cluster_response import DeleteClustersCollectionsIdClusterResponse
from .types.delete_clusters_id_response import DeleteClustersIdResponse
from .types.get_clusters_analytics_bridges_response import GetClustersAnalyticsBridgesResponse
from .types.get_clusters_analytics_overlaps_response import GetClustersAnalyticsOverlapsResponse
from .types.get_clusters_content_analysis_collection_id_response import GetClustersContentAnalysisCollectionIdResponse
from .types.get_clusters_for_collection_collection_id_response import GetClustersForCollectionCollectionIdResponse
from .types.get_clusters_health_response import GetClustersHealthResponse
from .types.get_clusters_id_response import GetClustersIdResponse
from .types.get_clusters_id_stats_response import GetClustersIdStatsResponse
from .types.get_clusters_intelligence_suggestions_collection_id_response import (
    GetClustersIntelligenceSuggestionsCollectionIdResponse,
)
from .types.get_clusters_response import GetClustersResponse
from .types.post_clusters_auto_generate_collection_id_response import PostClustersAutoGenerateCollectionIdResponse
from .types.post_clusters_cluster_id_split_response import PostClustersClusterIdSplitResponse
from .types.post_clusters_id_collections_collection_id_response import PostClustersIdCollectionsCollectionIdResponse
from .types.post_clusters_intelligence_suggestions_suggestion_id_accept_response import (
    PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse,
)
from .types.post_clusters_intelligence_suggestions_suggestion_id_dismiss_response import (
    PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse,
)
from .types.post_clusters_merge_response import PostClustersMergeResponse
from .types.post_clusters_rebalance_response import PostClustersRebalanceResponse
from .types.post_clusters_request_type import PostClustersRequestType
from .types.post_clusters_response import PostClustersResponse
from .types.put_clusters_id_response import PutClustersIdResponse


OMIT = typing.cast(typing.Any, ...)


class ClustersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClustersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClustersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClustersClient
        """
        return self._raw_client

    def get_users_clusters(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetClustersResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersResponse
            List of user clusters

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_users_clusters()
        """
        _response = self._raw_client.get_users_clusters(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def create_a_new_cluster(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[PostClustersRequestType] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostClustersResponse:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        type : typing.Optional[PostClustersRequestType]

        settings : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersResponse
            Cluster created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.create_a_new_cluster(
            name="name",
        )
        """
        _response = self._raw_client.create_a_new_cluster(
            name=name, description=description, type=type, settings=settings, request_options=request_options
        )
        return _response.data

    def auto_generate_cluster_for_collection(
        self, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostClustersAutoGenerateCollectionIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersAutoGenerateCollectionIdResponse
            Auto-generated cluster created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.auto_generate_cluster_for_collection(
            collection_id=1,
        )
        """
        _response = self._raw_client.auto_generate_cluster_for_collection(
            collection_id, request_options=request_options
        )
        return _response.data

    def get_content_based_cluster_analysis_for_collection(
        self,
        collection_id: int,
        *,
        max_clusters: typing.Optional[int] = None,
        min_cluster_size: typing.Optional[int] = None,
        similarity_threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetClustersContentAnalysisCollectionIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        max_clusters : typing.Optional[int]

        min_cluster_size : typing.Optional[int]

        similarity_threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersContentAnalysisCollectionIdResponse
            Content-based cluster analysis

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_content_based_cluster_analysis_for_collection(
            collection_id=1,
        )
        """
        _response = self._raw_client.get_content_based_cluster_analysis_for_collection(
            collection_id,
            max_clusters=max_clusters,
            min_cluster_size=min_cluster_size,
            similarity_threshold=similarity_threshold,
            request_options=request_options,
        )
        return _response.data

    def get_or_create_cluster_for_collection(
        self, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersForCollectionCollectionIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersForCollectionCollectionIdResponse
            Cluster for collection

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_or_create_cluster_for_collection(
            collection_id=1,
        )
        """
        _response = self._raw_client.get_or_create_cluster_for_collection(
            collection_id, request_options=request_options
        )
        return _response.data

    def get_cluster_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersIdResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersIdResponse
            Cluster details with collections

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_cluster_details(
            id=1,
        )
        """
        _response = self._raw_client.get_cluster_details(id, request_options=request_options)
        return _response.data

    def update_cluster(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutClustersIdResponse:
        """
        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        settings : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutClustersIdResponse
            Cluster updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.update_cluster(
            id=1,
        )
        """
        _response = self._raw_client.update_cluster(
            id, name=name, description=description, settings=settings, request_options=request_options
        )
        return _response.data

    def delete_cluster(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClustersIdResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteClustersIdResponse
            Cluster deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.delete_cluster(
            id=1,
        )
        """
        _response = self._raw_client.delete_cluster(id, request_options=request_options)
        return _response.data

    def add_collection_to_cluster(
        self, id: int, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostClustersIdCollectionsCollectionIdResponse:
        """
        Parameters
        ----------
        id : int

        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersIdCollectionsCollectionIdResponse
            Collection added to cluster successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.add_collection_to_cluster(
            id=1,
            collection_id=1,
        )
        """
        _response = self._raw_client.add_collection_to_cluster(id, collection_id, request_options=request_options)
        return _response.data

    def get_cluster_statistics(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersIdStatsResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersIdStatsResponse
            Cluster statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_cluster_statistics(
            id=1,
        )
        """
        _response = self._raw_client.get_cluster_statistics(id, request_options=request_options)
        return _response.data

    def remove_collection_from_cluster(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClustersCollectionsIdClusterResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteClustersCollectionsIdClusterResponse
            Collection removed from cluster successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.remove_collection_from_cluster(
            id=1,
        )
        """
        _response = self._raw_client.remove_collection_from_cluster(id, request_options=request_options)
        return _response.data

    def get_intelligent_cluster_suggestions_for_a_collection(
        self,
        collection_id: int,
        *,
        threshold: typing.Optional[float] = None,
        max_suggestions: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetClustersIntelligenceSuggestionsCollectionIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        threshold : typing.Optional[float]

        max_suggestions : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersIntelligenceSuggestionsCollectionIdResponse
            Cluster suggestions returned successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_intelligent_cluster_suggestions_for_a_collection(
            collection_id=1,
        )
        """
        _response = self._raw_client.get_intelligent_cluster_suggestions_for_a_collection(
            collection_id, threshold=threshold, max_suggestions=max_suggestions, request_options=request_options
        )
        return _response.data

    def accept_a_cluster_suggestion(
        self, suggestion_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse:
        """
        Parameters
        ----------
        suggestion_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse
            Suggestion accepted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.accept_a_cluster_suggestion(
            suggestion_id=1,
        )
        """
        _response = self._raw_client.accept_a_cluster_suggestion(suggestion_id, request_options=request_options)
        return _response.data

    def dismiss_a_cluster_suggestion(
        self, suggestion_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse:
        """
        Parameters
        ----------
        suggestion_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse
            Suggestion dismissed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.dismiss_a_cluster_suggestion(
            suggestion_id=1,
        )
        """
        _response = self._raw_client.dismiss_a_cluster_suggestion(suggestion_id, request_options=request_options)
        return _response.data

    def get_cluster_overlap_analysis(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersAnalyticsOverlapsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersAnalyticsOverlapsResponse
            Cluster overlap analysis

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_cluster_overlap_analysis()
        """
        _response = self._raw_client.get_cluster_overlap_analysis(request_options=request_options)
        return _response.data

    def find_bridge_documents_across_clusters(
        self,
        *,
        min_clusters: typing.Optional[int] = None,
        similarity_threshold: typing.Optional[float] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetClustersAnalyticsBridgesResponse:
        """
        Parameters
        ----------
        min_clusters : typing.Optional[int]

        similarity_threshold : typing.Optional[float]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersAnalyticsBridgesResponse
            Bridge documents analysis

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.find_bridge_documents_across_clusters()
        """
        _response = self._raw_client.find_bridge_documents_across_clusters(
            min_clusters=min_clusters,
            similarity_threshold=similarity_threshold,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def get_cluster_health_analysis(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersHealthResponse
            Cluster health analysis

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_cluster_health_analysis()
        """
        _response = self._raw_client.get_cluster_health_analysis(request_options=request_options)
        return _response.data

    def split_a_cluster_into_smaller_clusters(
        self,
        cluster_id: int,
        *,
        max_clusters: typing.Optional[int] = OMIT,
        min_collections: typing.Optional[int] = OMIT,
        preserve_original: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostClustersClusterIdSplitResponse:
        """
        Parameters
        ----------
        cluster_id : int

        max_clusters : typing.Optional[int]

        min_collections : typing.Optional[int]

        preserve_original : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersClusterIdSplitResponse
            Cluster split successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.split_a_cluster_into_smaller_clusters(
            cluster_id=1,
        )
        """
        _response = self._raw_client.split_a_cluster_into_smaller_clusters(
            cluster_id,
            max_clusters=max_clusters,
            min_collections=min_collections,
            preserve_original=preserve_original,
            request_options=request_options,
        )
        return _response.data

    def merge_multiple_clusters_into_one(
        self,
        *,
        cluster_ids: typing.Sequence[int],
        new_cluster_name: typing.Optional[str] = OMIT,
        new_cluster_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostClustersMergeResponse:
        """
        Parameters
        ----------
        cluster_ids : typing.Sequence[int]
            Array of cluster IDs to merge

        new_cluster_name : typing.Optional[str]
            Optional name for merged cluster

        new_cluster_description : typing.Optional[str]
            Optional description for merged cluster

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersMergeResponse
            Clusters merged successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.merge_multiple_clusters_into_one(
            cluster_ids=[1],
        )
        """
        _response = self._raw_client.merge_multiple_clusters_into_one(
            cluster_ids=cluster_ids,
            new_cluster_name=new_cluster_name,
            new_cluster_description=new_cluster_description,
            request_options=request_options,
        )
        return _response.data

    def trigger_cluster_rebalancing(
        self,
        *,
        max_cluster_size: typing.Optional[int] = OMIT,
        min_cluster_size: typing.Optional[int] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostClustersRebalanceResponse:
        """
        Parameters
        ----------
        max_cluster_size : typing.Optional[int]

        min_cluster_size : typing.Optional[int]

        similarity_threshold : typing.Optional[float]

        dry_run : typing.Optional[bool]
            Preview changes without applying them

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersRebalanceResponse
            Cluster rebalancing completed or preview generated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.trigger_cluster_rebalancing()
        """
        _response = self._raw_client.trigger_cluster_rebalancing(
            max_cluster_size=max_cluster_size,
            min_cluster_size=min_cluster_size,
            similarity_threshold=similarity_threshold,
            dry_run=dry_run,
            request_options=request_options,
        )
        return _response.data


class AsyncClustersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClustersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClustersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClustersClient
        """
        return self._raw_client

    async def get_users_clusters(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetClustersResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersResponse
            List of user clusters

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_users_clusters()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users_clusters(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def create_a_new_cluster(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[PostClustersRequestType] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostClustersResponse:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        type : typing.Optional[PostClustersRequestType]

        settings : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersResponse
            Cluster created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.create_a_new_cluster(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_cluster(
            name=name, description=description, type=type, settings=settings, request_options=request_options
        )
        return _response.data

    async def auto_generate_cluster_for_collection(
        self, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostClustersAutoGenerateCollectionIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersAutoGenerateCollectionIdResponse
            Auto-generated cluster created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.auto_generate_cluster_for_collection(
                collection_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.auto_generate_cluster_for_collection(
            collection_id, request_options=request_options
        )
        return _response.data

    async def get_content_based_cluster_analysis_for_collection(
        self,
        collection_id: int,
        *,
        max_clusters: typing.Optional[int] = None,
        min_cluster_size: typing.Optional[int] = None,
        similarity_threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetClustersContentAnalysisCollectionIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        max_clusters : typing.Optional[int]

        min_cluster_size : typing.Optional[int]

        similarity_threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersContentAnalysisCollectionIdResponse
            Content-based cluster analysis

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_content_based_cluster_analysis_for_collection(
                collection_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_content_based_cluster_analysis_for_collection(
            collection_id,
            max_clusters=max_clusters,
            min_cluster_size=min_cluster_size,
            similarity_threshold=similarity_threshold,
            request_options=request_options,
        )
        return _response.data

    async def get_or_create_cluster_for_collection(
        self, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersForCollectionCollectionIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersForCollectionCollectionIdResponse
            Cluster for collection

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_or_create_cluster_for_collection(
                collection_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_or_create_cluster_for_collection(
            collection_id, request_options=request_options
        )
        return _response.data

    async def get_cluster_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersIdResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersIdResponse
            Cluster details with collections

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_cluster_details(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_details(id, request_options=request_options)
        return _response.data

    async def update_cluster(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutClustersIdResponse:
        """
        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        settings : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutClustersIdResponse
            Cluster updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.update_cluster(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_cluster(
            id, name=name, description=description, settings=settings, request_options=request_options
        )
        return _response.data

    async def delete_cluster(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClustersIdResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteClustersIdResponse
            Cluster deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.delete_cluster(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cluster(id, request_options=request_options)
        return _response.data

    async def add_collection_to_cluster(
        self, id: int, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostClustersIdCollectionsCollectionIdResponse:
        """
        Parameters
        ----------
        id : int

        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersIdCollectionsCollectionIdResponse
            Collection added to cluster successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.add_collection_to_cluster(
                id=1,
                collection_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_collection_to_cluster(id, collection_id, request_options=request_options)
        return _response.data

    async def get_cluster_statistics(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersIdStatsResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersIdStatsResponse
            Cluster statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_cluster_statistics(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_statistics(id, request_options=request_options)
        return _response.data

    async def remove_collection_from_cluster(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClustersCollectionsIdClusterResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteClustersCollectionsIdClusterResponse
            Collection removed from cluster successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.remove_collection_from_cluster(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_collection_from_cluster(id, request_options=request_options)
        return _response.data

    async def get_intelligent_cluster_suggestions_for_a_collection(
        self,
        collection_id: int,
        *,
        threshold: typing.Optional[float] = None,
        max_suggestions: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetClustersIntelligenceSuggestionsCollectionIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        threshold : typing.Optional[float]

        max_suggestions : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersIntelligenceSuggestionsCollectionIdResponse
            Cluster suggestions returned successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_intelligent_cluster_suggestions_for_a_collection(
                collection_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_intelligent_cluster_suggestions_for_a_collection(
            collection_id, threshold=threshold, max_suggestions=max_suggestions, request_options=request_options
        )
        return _response.data

    async def accept_a_cluster_suggestion(
        self, suggestion_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse:
        """
        Parameters
        ----------
        suggestion_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse
            Suggestion accepted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.accept_a_cluster_suggestion(
                suggestion_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_a_cluster_suggestion(suggestion_id, request_options=request_options)
        return _response.data

    async def dismiss_a_cluster_suggestion(
        self, suggestion_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse:
        """
        Parameters
        ----------
        suggestion_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse
            Suggestion dismissed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.dismiss_a_cluster_suggestion(
                suggestion_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dismiss_a_cluster_suggestion(suggestion_id, request_options=request_options)
        return _response.data

    async def get_cluster_overlap_analysis(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersAnalyticsOverlapsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersAnalyticsOverlapsResponse
            Cluster overlap analysis

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_cluster_overlap_analysis()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_overlap_analysis(request_options=request_options)
        return _response.data

    async def find_bridge_documents_across_clusters(
        self,
        *,
        min_clusters: typing.Optional[int] = None,
        similarity_threshold: typing.Optional[float] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetClustersAnalyticsBridgesResponse:
        """
        Parameters
        ----------
        min_clusters : typing.Optional[int]

        similarity_threshold : typing.Optional[float]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersAnalyticsBridgesResponse
            Bridge documents analysis

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.find_bridge_documents_across_clusters()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_bridge_documents_across_clusters(
            min_clusters=min_clusters,
            similarity_threshold=similarity_threshold,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def get_cluster_health_analysis(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClustersHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClustersHealthResponse
            Cluster health analysis

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_cluster_health_analysis()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_health_analysis(request_options=request_options)
        return _response.data

    async def split_a_cluster_into_smaller_clusters(
        self,
        cluster_id: int,
        *,
        max_clusters: typing.Optional[int] = OMIT,
        min_collections: typing.Optional[int] = OMIT,
        preserve_original: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostClustersClusterIdSplitResponse:
        """
        Parameters
        ----------
        cluster_id : int

        max_clusters : typing.Optional[int]

        min_collections : typing.Optional[int]

        preserve_original : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersClusterIdSplitResponse
            Cluster split successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.split_a_cluster_into_smaller_clusters(
                cluster_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.split_a_cluster_into_smaller_clusters(
            cluster_id,
            max_clusters=max_clusters,
            min_collections=min_collections,
            preserve_original=preserve_original,
            request_options=request_options,
        )
        return _response.data

    async def merge_multiple_clusters_into_one(
        self,
        *,
        cluster_ids: typing.Sequence[int],
        new_cluster_name: typing.Optional[str] = OMIT,
        new_cluster_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostClustersMergeResponse:
        """
        Parameters
        ----------
        cluster_ids : typing.Sequence[int]
            Array of cluster IDs to merge

        new_cluster_name : typing.Optional[str]
            Optional name for merged cluster

        new_cluster_description : typing.Optional[str]
            Optional description for merged cluster

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersMergeResponse
            Clusters merged successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.merge_multiple_clusters_into_one(
                cluster_ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.merge_multiple_clusters_into_one(
            cluster_ids=cluster_ids,
            new_cluster_name=new_cluster_name,
            new_cluster_description=new_cluster_description,
            request_options=request_options,
        )
        return _response.data

    async def trigger_cluster_rebalancing(
        self,
        *,
        max_cluster_size: typing.Optional[int] = OMIT,
        min_cluster_size: typing.Optional[int] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostClustersRebalanceResponse:
        """
        Parameters
        ----------
        max_cluster_size : typing.Optional[int]

        min_cluster_size : typing.Optional[int]

        similarity_threshold : typing.Optional[float]

        dry_run : typing.Optional[bool]
            Preview changes without applying them

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostClustersRebalanceResponse
            Cluster rebalancing completed or preview generated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.trigger_cluster_rebalancing()


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_cluster_rebalancing(
            max_cluster_size=max_cluster_size,
            min_cluster_size=min_cluster_size,
            similarity_threshold=similarity_threshold,
            dry_run=dry_run,
            request_options=request_options,
        )
        return _response.data
