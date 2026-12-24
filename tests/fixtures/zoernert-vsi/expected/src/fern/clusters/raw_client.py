

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawClustersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_users_clusters(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetClustersResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetClustersResponse]
            List of user clusters
        """
        _response = self._client_wrapper.httpx_client.request(
            "clusters",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersResponse,
                    parse_obj_as(
                        type_=GetClustersResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_a_new_cluster(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[PostClustersRequestType] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostClustersResponse]:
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
        HttpResponse[PostClustersResponse]
            Cluster created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "clusters",
            method="POST",
            json={
                "name": name,
                "description": description,
                "type": type,
                "settings": settings,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersResponse,
                    parse_obj_as(
                        type_=PostClustersResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def auto_generate_cluster_for_collection(
        self, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostClustersAutoGenerateCollectionIdResponse]:
        """
        Parameters
        ----------
        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostClustersAutoGenerateCollectionIdResponse]
            Auto-generated cluster created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/auto-generate/{encode_path_param(collection_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersAutoGenerateCollectionIdResponse,
                    parse_obj_as(
                        type_=PostClustersAutoGenerateCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_content_based_cluster_analysis_for_collection(
        self,
        collection_id: int,
        *,
        max_clusters: typing.Optional[int] = None,
        min_cluster_size: typing.Optional[int] = None,
        similarity_threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetClustersContentAnalysisCollectionIdResponse]:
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
        HttpResponse[GetClustersContentAnalysisCollectionIdResponse]
            Content-based cluster analysis
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/content-analysis/{encode_path_param(collection_id)}",
            method="GET",
            params={
                "maxClusters": max_clusters,
                "minClusterSize": min_cluster_size,
                "similarityThreshold": similarity_threshold,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersContentAnalysisCollectionIdResponse,
                    parse_obj_as(
                        type_=GetClustersContentAnalysisCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_or_create_cluster_for_collection(
        self, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetClustersForCollectionCollectionIdResponse]:
        """
        Parameters
        ----------
        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetClustersForCollectionCollectionIdResponse]
            Cluster for collection
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/for-collection/{encode_path_param(collection_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersForCollectionCollectionIdResponse,
                    parse_obj_as(
                        type_=GetClustersForCollectionCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_cluster_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetClustersIdResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetClustersIdResponse]
            Cluster details with collections
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersIdResponse,
                    parse_obj_as(
                        type_=GetClustersIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_cluster(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PutClustersIdResponse]:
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
        HttpResponse[PutClustersIdResponse]
            Cluster updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "settings": settings,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PutClustersIdResponse,
                    parse_obj_as(
                        type_=PutClustersIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_cluster(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteClustersIdResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteClustersIdResponse]
            Cluster deleted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteClustersIdResponse,
                    parse_obj_as(
                        type_=DeleteClustersIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def add_collection_to_cluster(
        self, id: int, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostClustersIdCollectionsCollectionIdResponse]:
        """
        Parameters
        ----------
        id : int

        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostClustersIdCollectionsCollectionIdResponse]
            Collection added to cluster successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}/collections/{encode_path_param(collection_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersIdCollectionsCollectionIdResponse,
                    parse_obj_as(
                        type_=PostClustersIdCollectionsCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_cluster_statistics(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetClustersIdStatsResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetClustersIdStatsResponse]
            Cluster statistics
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersIdStatsResponse,
                    parse_obj_as(
                        type_=GetClustersIdStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def remove_collection_from_cluster(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteClustersCollectionsIdClusterResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteClustersCollectionsIdClusterResponse]
            Collection removed from cluster successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/collections/{encode_path_param(id)}/cluster",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteClustersCollectionsIdClusterResponse,
                    parse_obj_as(
                        type_=DeleteClustersCollectionsIdClusterResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_intelligent_cluster_suggestions_for_a_collection(
        self,
        collection_id: int,
        *,
        threshold: typing.Optional[float] = None,
        max_suggestions: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetClustersIntelligenceSuggestionsCollectionIdResponse]:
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
        HttpResponse[GetClustersIntelligenceSuggestionsCollectionIdResponse]
            Cluster suggestions returned successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/intelligence/suggestions/{encode_path_param(collection_id)}",
            method="GET",
            params={
                "threshold": threshold,
                "maxSuggestions": max_suggestions,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersIntelligenceSuggestionsCollectionIdResponse,
                    parse_obj_as(
                        type_=GetClustersIntelligenceSuggestionsCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def accept_a_cluster_suggestion(
        self, suggestion_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse]:
        """
        Parameters
        ----------
        suggestion_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse]
            Suggestion accepted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/intelligence/suggestions/{encode_path_param(suggestion_id)}/accept",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse,
                    parse_obj_as(
                        type_=PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def dismiss_a_cluster_suggestion(
        self, suggestion_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse]:
        """
        Parameters
        ----------
        suggestion_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse]
            Suggestion dismissed successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/intelligence/suggestions/{encode_path_param(suggestion_id)}/dismiss",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse,
                    parse_obj_as(
                        type_=PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_cluster_overlap_analysis(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetClustersAnalyticsOverlapsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetClustersAnalyticsOverlapsResponse]
            Cluster overlap analysis
        """
        _response = self._client_wrapper.httpx_client.request(
            "clusters/analytics/overlaps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersAnalyticsOverlapsResponse,
                    parse_obj_as(
                        type_=GetClustersAnalyticsOverlapsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def find_bridge_documents_across_clusters(
        self,
        *,
        min_clusters: typing.Optional[int] = None,
        similarity_threshold: typing.Optional[float] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetClustersAnalyticsBridgesResponse]:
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
        HttpResponse[GetClustersAnalyticsBridgesResponse]
            Bridge documents analysis
        """
        _response = self._client_wrapper.httpx_client.request(
            "clusters/analytics/bridges",
            method="GET",
            params={
                "minClusters": min_clusters,
                "similarityThreshold": similarity_threshold,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersAnalyticsBridgesResponse,
                    parse_obj_as(
                        type_=GetClustersAnalyticsBridgesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_cluster_health_analysis(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetClustersHealthResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetClustersHealthResponse]
            Cluster health analysis
        """
        _response = self._client_wrapper.httpx_client.request(
            "clusters/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersHealthResponse,
                    parse_obj_as(
                        type_=GetClustersHealthResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def split_a_cluster_into_smaller_clusters(
        self,
        cluster_id: int,
        *,
        max_clusters: typing.Optional[int] = OMIT,
        min_collections: typing.Optional[int] = OMIT,
        preserve_original: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostClustersClusterIdSplitResponse]:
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
        HttpResponse[PostClustersClusterIdSplitResponse]
            Cluster split successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(cluster_id)}/split",
            method="POST",
            json={
                "maxClusters": max_clusters,
                "minCollections": min_collections,
                "preserveOriginal": preserve_original,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersClusterIdSplitResponse,
                    parse_obj_as(
                        type_=PostClustersClusterIdSplitResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def merge_multiple_clusters_into_one(
        self,
        *,
        cluster_ids: typing.Sequence[int],
        new_cluster_name: typing.Optional[str] = OMIT,
        new_cluster_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostClustersMergeResponse]:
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
        HttpResponse[PostClustersMergeResponse]
            Clusters merged successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "clusters/merge",
            method="POST",
            json={
                "clusterIds": cluster_ids,
                "newClusterName": new_cluster_name,
                "newClusterDescription": new_cluster_description,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersMergeResponse,
                    parse_obj_as(
                        type_=PostClustersMergeResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def trigger_cluster_rebalancing(
        self,
        *,
        max_cluster_size: typing.Optional[int] = OMIT,
        min_cluster_size: typing.Optional[int] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostClustersRebalanceResponse]:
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
        HttpResponse[PostClustersRebalanceResponse]
            Cluster rebalancing completed or preview generated
        """
        _response = self._client_wrapper.httpx_client.request(
            "clusters/rebalance",
            method="POST",
            json={
                "maxClusterSize": max_cluster_size,
                "minClusterSize": min_cluster_size,
                "similarityThreshold": similarity_threshold,
                "dryRun": dry_run,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersRebalanceResponse,
                    parse_obj_as(
                        type_=PostClustersRebalanceResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawClustersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_users_clusters(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetClustersResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetClustersResponse]
            List of user clusters
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clusters",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersResponse,
                    parse_obj_as(
                        type_=GetClustersResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_a_new_cluster(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[PostClustersRequestType] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostClustersResponse]:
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
        AsyncHttpResponse[PostClustersResponse]
            Cluster created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clusters",
            method="POST",
            json={
                "name": name,
                "description": description,
                "type": type,
                "settings": settings,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersResponse,
                    parse_obj_as(
                        type_=PostClustersResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def auto_generate_cluster_for_collection(
        self, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostClustersAutoGenerateCollectionIdResponse]:
        """
        Parameters
        ----------
        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostClustersAutoGenerateCollectionIdResponse]
            Auto-generated cluster created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/auto-generate/{encode_path_param(collection_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersAutoGenerateCollectionIdResponse,
                    parse_obj_as(
                        type_=PostClustersAutoGenerateCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_content_based_cluster_analysis_for_collection(
        self,
        collection_id: int,
        *,
        max_clusters: typing.Optional[int] = None,
        min_cluster_size: typing.Optional[int] = None,
        similarity_threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetClustersContentAnalysisCollectionIdResponse]:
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
        AsyncHttpResponse[GetClustersContentAnalysisCollectionIdResponse]
            Content-based cluster analysis
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/content-analysis/{encode_path_param(collection_id)}",
            method="GET",
            params={
                "maxClusters": max_clusters,
                "minClusterSize": min_cluster_size,
                "similarityThreshold": similarity_threshold,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersContentAnalysisCollectionIdResponse,
                    parse_obj_as(
                        type_=GetClustersContentAnalysisCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_or_create_cluster_for_collection(
        self, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetClustersForCollectionCollectionIdResponse]:
        """
        Parameters
        ----------
        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetClustersForCollectionCollectionIdResponse]
            Cluster for collection
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/for-collection/{encode_path_param(collection_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersForCollectionCollectionIdResponse,
                    parse_obj_as(
                        type_=GetClustersForCollectionCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_cluster_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetClustersIdResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetClustersIdResponse]
            Cluster details with collections
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersIdResponse,
                    parse_obj_as(
                        type_=GetClustersIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_cluster(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PutClustersIdResponse]:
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
        AsyncHttpResponse[PutClustersIdResponse]
            Cluster updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "settings": settings,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PutClustersIdResponse,
                    parse_obj_as(
                        type_=PutClustersIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_cluster(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteClustersIdResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteClustersIdResponse]
            Cluster deleted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteClustersIdResponse,
                    parse_obj_as(
                        type_=DeleteClustersIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def add_collection_to_cluster(
        self, id: int, collection_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostClustersIdCollectionsCollectionIdResponse]:
        """
        Parameters
        ----------
        id : int

        collection_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostClustersIdCollectionsCollectionIdResponse]
            Collection added to cluster successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}/collections/{encode_path_param(collection_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersIdCollectionsCollectionIdResponse,
                    parse_obj_as(
                        type_=PostClustersIdCollectionsCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_cluster_statistics(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetClustersIdStatsResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetClustersIdStatsResponse]
            Cluster statistics
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(id)}/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersIdStatsResponse,
                    parse_obj_as(
                        type_=GetClustersIdStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def remove_collection_from_cluster(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteClustersCollectionsIdClusterResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteClustersCollectionsIdClusterResponse]
            Collection removed from cluster successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/collections/{encode_path_param(id)}/cluster",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteClustersCollectionsIdClusterResponse,
                    parse_obj_as(
                        type_=DeleteClustersCollectionsIdClusterResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_intelligent_cluster_suggestions_for_a_collection(
        self,
        collection_id: int,
        *,
        threshold: typing.Optional[float] = None,
        max_suggestions: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetClustersIntelligenceSuggestionsCollectionIdResponse]:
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
        AsyncHttpResponse[GetClustersIntelligenceSuggestionsCollectionIdResponse]
            Cluster suggestions returned successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/intelligence/suggestions/{encode_path_param(collection_id)}",
            method="GET",
            params={
                "threshold": threshold,
                "maxSuggestions": max_suggestions,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersIntelligenceSuggestionsCollectionIdResponse,
                    parse_obj_as(
                        type_=GetClustersIntelligenceSuggestionsCollectionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def accept_a_cluster_suggestion(
        self, suggestion_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse]:
        """
        Parameters
        ----------
        suggestion_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse]
            Suggestion accepted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/intelligence/suggestions/{encode_path_param(suggestion_id)}/accept",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse,
                    parse_obj_as(
                        type_=PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def dismiss_a_cluster_suggestion(
        self, suggestion_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse]:
        """
        Parameters
        ----------
        suggestion_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse]
            Suggestion dismissed successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/intelligence/suggestions/{encode_path_param(suggestion_id)}/dismiss",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse,
                    parse_obj_as(
                        type_=PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_cluster_overlap_analysis(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetClustersAnalyticsOverlapsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetClustersAnalyticsOverlapsResponse]
            Cluster overlap analysis
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clusters/analytics/overlaps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersAnalyticsOverlapsResponse,
                    parse_obj_as(
                        type_=GetClustersAnalyticsOverlapsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def find_bridge_documents_across_clusters(
        self,
        *,
        min_clusters: typing.Optional[int] = None,
        similarity_threshold: typing.Optional[float] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetClustersAnalyticsBridgesResponse]:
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
        AsyncHttpResponse[GetClustersAnalyticsBridgesResponse]
            Bridge documents analysis
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clusters/analytics/bridges",
            method="GET",
            params={
                "minClusters": min_clusters,
                "similarityThreshold": similarity_threshold,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersAnalyticsBridgesResponse,
                    parse_obj_as(
                        type_=GetClustersAnalyticsBridgesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_cluster_health_analysis(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetClustersHealthResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetClustersHealthResponse]
            Cluster health analysis
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clusters/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetClustersHealthResponse,
                    parse_obj_as(
                        type_=GetClustersHealthResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def split_a_cluster_into_smaller_clusters(
        self,
        cluster_id: int,
        *,
        max_clusters: typing.Optional[int] = OMIT,
        min_collections: typing.Optional[int] = OMIT,
        preserve_original: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostClustersClusterIdSplitResponse]:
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
        AsyncHttpResponse[PostClustersClusterIdSplitResponse]
            Cluster split successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"clusters/{encode_path_param(cluster_id)}/split",
            method="POST",
            json={
                "maxClusters": max_clusters,
                "minCollections": min_collections,
                "preserveOriginal": preserve_original,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersClusterIdSplitResponse,
                    parse_obj_as(
                        type_=PostClustersClusterIdSplitResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def merge_multiple_clusters_into_one(
        self,
        *,
        cluster_ids: typing.Sequence[int],
        new_cluster_name: typing.Optional[str] = OMIT,
        new_cluster_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostClustersMergeResponse]:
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
        AsyncHttpResponse[PostClustersMergeResponse]
            Clusters merged successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clusters/merge",
            method="POST",
            json={
                "clusterIds": cluster_ids,
                "newClusterName": new_cluster_name,
                "newClusterDescription": new_cluster_description,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersMergeResponse,
                    parse_obj_as(
                        type_=PostClustersMergeResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def trigger_cluster_rebalancing(
        self,
        *,
        max_cluster_size: typing.Optional[int] = OMIT,
        min_cluster_size: typing.Optional[int] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostClustersRebalanceResponse]:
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
        AsyncHttpResponse[PostClustersRebalanceResponse]
            Cluster rebalancing completed or preview generated
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clusters/rebalance",
            method="POST",
            json={
                "maxClusterSize": max_cluster_size,
                "minClusterSize": min_cluster_size,
                "similarityThreshold": similarity_threshold,
                "dryRun": dry_run,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostClustersRebalanceResponse,
                    parse_obj_as(
                        type_=PostClustersRebalanceResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
