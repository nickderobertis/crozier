

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..types.capabilities_response import CapabilitiesResponse
from ..types.collection_alias_drop_response import CollectionAliasDropResponse
from ..types.collection_alias_list_response import CollectionAliasListResponse
from ..types.collection_alias_response import CollectionAliasResponse
from ..types.collection_get_response import CollectionGetResponse
from ..types.collection_limits_response import CollectionLimitsResponse
from ..types.collection_list_response import CollectionListResponse
from ..types.collection_status_response import CollectionStatusResponse
from ..types.collection_vectors_response import CollectionVectorsResponse
from ..types.context_graph_direction import ContextGraphDirection
from ..types.context_index_kind import ContextIndexKind
from ..types.context_joint_response import ContextJointResponse
from ..types.context_metric import ContextMetric
from ..types.context_onboarding_response import ContextOnboardingResponse
from ..types.context_query_plan import ContextQueryPlan
from ..types.context_source_request import ContextSourceRequest
from ..types.context_vector_request import ContextVectorRequest
from ..types.count_response import CountResponse
from ..types.diagnostics_response import DiagnosticsResponse
from ..types.discovery_response import DiscoveryResponse
from ..types.embedding_migrations_response import EmbeddingMigrationsResponse
from ..types.facets_response import FacetsResponse
from ..types.filter_list_response import FilterListResponse
from ..types.graph_start import GraphStart
from ..types.index_advisor_response import IndexAdvisorResponse
from ..types.index_diagnostics_response import IndexDiagnosticsResponse
from ..types.index_memory_estimate_response import IndexMemoryEstimateResponse
from ..types.index_status_response import IndexStatusResponse
from ..types.joint_weights import JointWeights
from ..types.jsonb_filter_path_request import JsonbFilterPathRequest
from ..types.model_versions_response import ModelVersionsResponse
from ..types.operation_envelope import OperationEnvelope
from ..types.operation_list_response import OperationListResponse
from ..types.optimization_status_response import OptimizationStatusResponse
from ..types.payload_mutation_response import PayloadMutationResponse
from ..types.pg_context_collection_info_response import PgContextCollectionInfoResponse
from ..types.pg_context_scored_response import PgContextScoredResponse
from ..types.point_batch_response import PointBatchResponse
from ..types.point_mutation_response import PointMutationResponse
from ..types.point_scroll_response import PointScrollResponse
from ..types.point_status_response import PointStatusResponse
from ..types.preflight_response import PreflightResponse
from ..types.query_cohort_stats_response import QueryCohortStatsResponse
from ..types.query_execution_response import QueryExecutionResponse
from ..types.query_execution_stats_response import QueryExecutionStatsResponse
from ..types.query_explain_response import QueryExplainResponse
from ..types.rank_fusion_weights import RankFusionWeights
from ..types.ranked_response import RankedResponse
from ..types.raw_vector_search_response import RawVectorSearchResponse
from ..types.recall_check_response import RecallCheckResponse
from ..types.telemetry_response import TelemetryResponse
from ..types.vacuum_advice_response import VacuumAdviceResponse
from ..types.vector_configure_response import VectorConfigureResponse
from ..types.verification_response import VerificationResponse
from .types.context_vector_create_request_mode import ContextVectorCreateRequestMode
from .types.raw_vector_search_request_metric import RawVectorSearchRequestMetric
from .types.register_model_version_request_metric import RegisterModelVersionRequestMetric
from .types.runtime_context_update_collection_request_body import RuntimeContextUpdateCollectionRequestBody
from .types.update_embedding_migration_request_status import UpdateEmbeddingMigrationRequestStatus
from .types.vector_configure_request_status import VectorConfigureRequestStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawContextClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def runtime_context_list_collection_aliases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CollectionAliasListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionAliasListResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/aliases",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionAliasListResponse,
                    parse_obj_as(
                        type_=CollectionAliasListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_create_collection_alias(
        self, *, alias_name: str, target_collection_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CollectionAliasResponse]:
        """
        Parameters
        ----------
        alias_name : str

        target_collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionAliasResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/aliases",
            method="POST",
            json={
                "alias_name": alias_name,
                "target_collection_name": target_collection_name,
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
                    CollectionAliasResponse,
                    parse_obj_as(
                        type_=CollectionAliasResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_drop_collection_alias(
        self, alias_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CollectionAliasDropResponse]:
        """
        Parameters
        ----------
        alias_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionAliasDropResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/aliases/{encode_path_param(alias_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionAliasDropResponse,
                    parse_obj_as(
                        type_=CollectionAliasDropResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CapabilitiesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CapabilitiesResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/capabilities",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CapabilitiesResponse,
                    parse_obj_as(
                        type_=CapabilitiesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_list_collections(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CollectionListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionListResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/collections",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionListResponse,
                    parse_obj_as(
                        type_=CollectionListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_create_collection(
        self,
        *,
        name: str,
        source: ContextSourceRequest,
        vector: ContextVectorRequest,
        idempotency_key: typing.Optional[str] = None,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        index_kind: typing.Optional[ContextIndexKind] = OMIT,
        jsonb_filter_paths: typing.Optional[typing.Sequence[JsonbFilterPathRequest]] = OMIT,
        max_search_limit: typing.Optional[int] = OMIT,
        result_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        name : str

        source : ContextSourceRequest

        vector : ContextVectorRequest

        idempotency_key : typing.Optional[str]

        filter_columns : typing.Optional[typing.Sequence[str]]

        index_kind : typing.Optional[ContextIndexKind]

        jsonb_filter_paths : typing.Optional[typing.Sequence[JsonbFilterPathRequest]]

        max_search_limit : typing.Optional[int]

        result_columns : typing.Optional[typing.Sequence[str]]

        text_column : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/collections",
            method="POST",
            json={
                "filter_columns": filter_columns,
                "index_kind": index_kind,
                "jsonb_filter_paths": convert_and_respect_annotation_metadata(
                    object_=jsonb_filter_paths, annotation=typing.Sequence[JsonbFilterPathRequest], direction="write"
                ),
                "max_search_limit": max_search_limit,
                "name": name,
                "result_columns": result_columns,
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=ContextSourceRequest, direction="write"
                ),
                "text_column": text_column,
                "vector": convert_and_respect_annotation_metadata(
                    object_=vector, annotation=ContextVectorRequest, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_embedding_migrations(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EmbeddingMigrationsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmbeddingMigrationsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/embedding-migrations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmbeddingMigrationsResponse,
                    parse_obj_as(
                        type_=EmbeddingMigrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_create_embedding_migration(
        self,
        collection_name: str,
        *,
        collection: str,
        source_model_name: str,
        source_model_version: str,
        target_model_name: str,
        target_model_version: str,
        total_points: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EmbeddingMigrationsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        collection : str

        source_model_name : str

        source_model_version : str

        target_model_name : str

        target_model_version : str

        total_points : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmbeddingMigrationsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/embedding-migrations",
            method="POST",
            json={
                "collection": collection,
                "source_model_name": source_model_name,
                "source_model_version": source_model_version,
                "target_model_name": target_model_name,
                "target_model_version": target_model_version,
                "total_points": total_points,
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
                    EmbeddingMigrationsResponse,
                    parse_obj_as(
                        type_=EmbeddingMigrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_update_embedding_migration(
        self,
        collection_name: str,
        migration_id: int,
        *,
        processed_points: int,
        status: UpdateEmbeddingMigrationRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EmbeddingMigrationsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        migration_id : int

        processed_points : int

        status : UpdateEmbeddingMigrationRequestStatus

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmbeddingMigrationsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/embedding-migrations/{encode_path_param(migration_id)}",
            method="PATCH",
            json={
                "processed_points": processed_points,
                "status": status,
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
                    EmbeddingMigrationsResponse,
                    parse_obj_as(
                        type_=EmbeddingMigrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_index_advisor(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IndexAdvisorResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IndexAdvisorResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/index-advisor",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IndexAdvisorResponse,
                    parse_obj_as(
                        type_=IndexAdvisorResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_index_diagnostics(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IndexDiagnosticsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IndexDiagnosticsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/indexes/{encode_path_param(index_name)}/diagnostics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IndexDiagnosticsResponse,
                    parse_obj_as(
                        type_=IndexDiagnosticsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_estimate_index_memory(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IndexMemoryEstimateResponse]:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IndexMemoryEstimateResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/indexes/{encode_path_param(index_name)}/memory-estimate",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IndexMemoryEstimateResponse,
                    parse_obj_as(
                        type_=IndexMemoryEstimateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_index_status(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IndexStatusResponse]:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IndexStatusResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/indexes/{encode_path_param(index_name)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IndexStatusResponse,
                    parse_obj_as(
                        type_=IndexStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_vacuum_advice(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VacuumAdviceResponse]:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VacuumAdviceResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/indexes/{encode_path_param(index_name)}/vacuum-advice",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VacuumAdviceResponse,
                    parse_obj_as(
                        type_=VacuumAdviceResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_collection_info(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PgContextCollectionInfoResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PgContextCollectionInfoResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PgContextCollectionInfoResponse,
                    parse_obj_as(
                        type_=PgContextCollectionInfoResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_collection_limits(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CollectionLimitsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionLimitsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/limits",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionLimitsResponse,
                    parse_obj_as(
                        type_=CollectionLimitsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_configure_collection_limits(
        self,
        collection_name: str,
        *,
        strict_mode: bool,
        max_candidate_budget: typing.Optional[int] = OMIT,
        max_dimensions: typing.Optional[int] = OMIT,
        max_filter_nodes: typing.Optional[int] = OMIT,
        max_index_memory_bytes: typing.Optional[int] = OMIT,
        max_points: typing.Optional[int] = OMIT,
        max_search_limit: typing.Optional[int] = OMIT,
        max_vectors: typing.Optional[int] = OMIT,
        query_timeout_ms: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CollectionLimitsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        strict_mode : bool

        max_candidate_budget : typing.Optional[int]

        max_dimensions : typing.Optional[int]

        max_filter_nodes : typing.Optional[int]

        max_index_memory_bytes : typing.Optional[int]

        max_points : typing.Optional[int]

        max_search_limit : typing.Optional[int]

        max_vectors : typing.Optional[int]

        query_timeout_ms : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionLimitsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/limits",
            method="PATCH",
            json={
                "max_candidate_budget": max_candidate_budget,
                "max_dimensions": max_dimensions,
                "max_filter_nodes": max_filter_nodes,
                "max_index_memory_bytes": max_index_memory_bytes,
                "max_points": max_points,
                "max_search_limit": max_search_limit,
                "max_vectors": max_vectors,
                "query_timeout_ms": query_timeout_ms,
                "strict_mode": strict_mode,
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
                    CollectionLimitsResponse,
                    parse_obj_as(
                        type_=CollectionLimitsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_model_versions(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ModelVersionsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelVersionsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/model-versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelVersionsResponse,
                    parse_obj_as(
                        type_=ModelVersionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_register_model_version(
        self,
        collection_name: str,
        *,
        collection: str,
        dimensions: int,
        metric: RegisterModelVersionRequestMetric,
        model_name: str,
        model_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ModelVersionsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        collection : str

        dimensions : int

        metric : RegisterModelVersionRequestMetric

        model_name : str

        model_version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelVersionsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/model-versions",
            method="POST",
            json={
                "collection": collection,
                "dimensions": dimensions,
                "metric": metric,
                "model_name": model_name,
                "model_version": model_version,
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
                    ModelVersionsResponse,
                    parse_obj_as(
                        type_=ModelVersionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_optimization_status(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OptimizationStatusResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OptimizationStatusResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/optimization-status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OptimizationStatusResponse,
                    parse_obj_as(
                        type_=OptimizationStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_query_cohort_stats(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[QueryCohortStatsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[QueryCohortStatsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/query-cohort-stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueryCohortStatsResponse,
                    parse_obj_as(
                        type_=QueryCohortStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_query_execution_stats(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[QueryExecutionStatsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[QueryExecutionStatsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/query-execution-stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueryExecutionStatsResponse,
                    parse_obj_as(
                        type_=QueryExecutionStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_telemetry(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TelemetryResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TelemetryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/telemetry",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TelemetryResponse,
                    parse_obj_as(
                        type_=TelemetryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_collection_vectors(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CollectionVectorsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionVectorsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/vectors",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionVectorsResponse,
                    parse_obj_as(
                        type_=CollectionVectorsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_configure_vector(
        self,
        collection_name: str,
        vector_name: str,
        *,
        hnsw_options: typing.Dict[str, typing.Any],
        quantization_options: typing.Dict[str, typing.Any],
        status: VectorConfigureRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VectorConfigureResponse]:
        """
        Parameters
        ----------
        collection_name : str

        vector_name : str

        hnsw_options : typing.Dict[str, typing.Any]

        quantization_options : typing.Dict[str, typing.Any]

        status : VectorConfigureRequestStatus

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorConfigureResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/vectors/{encode_path_param(vector_name)}",
            method="PATCH",
            json={
                "hnsw_options": hnsw_options,
                "quantization_options": quantization_options,
                "status": status,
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
                    VectorConfigureResponse,
                    parse_obj_as(
                        type_=VectorConfigureResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_get_collection(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CollectionGetResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionGetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionGetResponse,
                    parse_obj_as(
                        type_=CollectionGetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_delete_collection(
        self,
        collection_id: str,
        *,
        confirm_collection_id: str,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        confirm_collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}",
            method="DELETE",
            json={
                "confirm_collection_id": confirm_collection_id,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_update_collection(
        self,
        collection_id: str,
        *,
        request: RuntimeContextUpdateCollectionRequestBody,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        request : RuntimeContextUpdateCollectionRequestBody

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}",
            method="PATCH",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=RuntimeContextUpdateCollectionRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_get_diagnostics(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DiagnosticsResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DiagnosticsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/diagnostics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiagnosticsResponse,
                    parse_obj_as(
                        type_=DiagnosticsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_list_filters(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FilterListResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FilterListResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/filters",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FilterListResponse,
                    parse_obj_as(
                        type_=FilterListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_add_filter_column(
        self,
        collection_id: str,
        *,
        column: str,
        key: str,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        column : str

        key : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/filters/columns",
            method="POST",
            json={
                "column": column,
                "key": key,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_add_filter_jsonb_path(
        self,
        collection_id: str,
        *,
        column: str,
        key: str,
        path: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        column : str

        key : str

        path : typing.Sequence[str]

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/filters/jsonb-paths",
            method="POST",
            json={
                "column": column,
                "key": key,
                "path": path,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_scroll_points(
        self,
        collection_id: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PointScrollResponse]:
        """
        Parameters
        ----------
        collection_id : str

        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PointScrollResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointScrollResponse,
                    parse_obj_as(
                        type_=PointScrollResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_delete_points(
        self,
        collection_id: str,
        *,
        source_keys: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PointMutationResponse]:
        """
        Parameters
        ----------
        collection_id : str

        source_keys : typing.Sequence[str]

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PointMutationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points/delete",
            method="POST",
            json={
                "source_keys": source_keys,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointMutationResponse,
                    parse_obj_as(
                        type_=PointMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_reconcile_points(
        self,
        collection_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points/reconcile",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_get_point_status(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PointStatusResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PointStatusResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointStatusResponse,
                    parse_obj_as(
                        type_=PointStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_upsert_points(
        self,
        collection_id: str,
        *,
        source_keys: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PointMutationResponse]:
        """
        Parameters
        ----------
        collection_id : str

        source_keys : typing.Sequence[str]

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PointMutationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points/upsert",
            method="POST",
            json={
                "source_keys": source_keys,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointMutationResponse,
                    parse_obj_as(
                        type_=PointMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_reindex_collection(
        self,
        collection_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/reindex",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_get_status(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CollectionStatusResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CollectionStatusResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionStatusResponse,
                    parse_obj_as(
                        type_=CollectionStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_add_vector(
        self,
        collection_id: str,
        *,
        dimensions: int,
        idempotency_key: typing.Optional[str] = None,
        column_name: typing.Optional[str] = OMIT,
        index_kind: typing.Optional[ContextIndexKind] = OMIT,
        metric: typing.Optional[ContextMetric] = OMIT,
        mode: typing.Optional[ContextVectorCreateRequestMode] = OMIT,
        name: typing.Optional[str] = OMIT,
        set_default: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        dimensions : int

        idempotency_key : typing.Optional[str]

        column_name : typing.Optional[str]

        index_kind : typing.Optional[ContextIndexKind]

        metric : typing.Optional[ContextMetric]

        mode : typing.Optional[ContextVectorCreateRequestMode]

        name : typing.Optional[str]

        set_default : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/vectors",
            method="POST",
            json={
                "column_name": column_name,
                "dimensions": dimensions,
                "index_kind": index_kind,
                "metric": metric,
                "mode": mode,
                "name": name,
                "set_default": set_default,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_verify_collection(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerificationResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerificationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/verify",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationResponse,
                    parse_obj_as(
                        type_=VerificationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_count(
        self,
        *,
        collection: str,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CountResponse]:
        """
        Parameters
        ----------
        collection : str

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CountResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/count",
            method="POST",
            json={
                "collection": collection,
                "filter": filter,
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
                    CountResponse,
                    parse_obj_as(
                        type_=CountResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_discover(
        self,
        *,
        schema_names: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DiscoveryResponse]:
        """
        Parameters
        ----------
        schema_names : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DiscoveryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/discover",
            method="POST",
            json={
                "schema_names": schema_names,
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
                    DiscoveryResponse,
                    parse_obj_as(
                        type_=DiscoveryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_explore(
        self,
        *,
        collection: str,
        context_point_ids: typing.Sequence[int],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PgContextScoredResponse]:
        """
        Parameters
        ----------
        collection : str

        context_point_ids : typing.Sequence[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PgContextScoredResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/explore",
            method="POST",
            json={
                "collection": collection,
                "context_point_ids": context_point_ids,
                "limit": limit,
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
                    PgContextScoredResponse,
                    parse_obj_as(
                        type_=PgContextScoredResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_facets(
        self,
        *,
        collection: str,
        field: str,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FacetsResponse]:
        """
        Parameters
        ----------
        collection : str

        field : str

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FacetsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/facets",
            method="POST",
            json={
                "collection": collection,
                "field": field,
                "filter": filter,
                "limit": limit,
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
                    FacetsResponse,
                    parse_obj_as(
                        type_=FacetsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_grouped_search(
        self,
        *,
        collection: str,
        group_by: str,
        idempotency_key: typing.Optional[str] = None,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        group_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        group_by : str

        idempotency_key : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        group_limit : typing.Optional[int]

        limit : typing.Optional[int]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RankedResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/grouped-search",
            method="POST",
            json={
                "collection": collection,
                "embedding": embedding,
                "group_by": group_by,
                "group_limit": group_limit,
                "limit": limit,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_graph_first(
        self,
        *,
        collection: str,
        start: GraphStart,
        idempotency_key: typing.Optional[str] = None,
        direction: typing.Optional[ContextGraphDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        graph_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        start : GraphStart

        idempotency_key : typing.Optional[str]

        direction : typing.Optional[ContextGraphDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        graph_limit : typing.Optional[int]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RankedResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/graph-first",
            method="POST",
            json={
                "collection": collection,
                "direction": direction,
                "embedding": embedding,
                "filter": filter,
                "graph_limit": graph_limit,
                "limit": limit,
                "max_depth": max_depth,
                "relationship_types": relationship_types,
                "start": convert_and_respect_annotation_metadata(
                    object_=start, annotation=GraphStart, direction="write"
                ),
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_joint(
        self,
        *,
        collection: str,
        idempotency_key: typing.Optional[str] = None,
        context_limit: typing.Optional[int] = OMIT,
        direction: typing.Optional[ContextGraphDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        graph_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        query: typing.Optional[str] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        seed_limit: typing.Optional[int] = OMIT,
        starts: typing.Optional[typing.Sequence[GraphStart]] = OMIT,
        text: typing.Optional[str] = OMIT,
        traversal_limit: typing.Optional[int] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        weights: typing.Optional[JointWeights] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContextJointResponse]:
        """
        Parameters
        ----------
        collection : str

        idempotency_key : typing.Optional[str]

        context_limit : typing.Optional[int]

        direction : typing.Optional[ContextGraphDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        graph_limit : typing.Optional[int]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        query : typing.Optional[str]

        relationship_types : typing.Optional[typing.Sequence[str]]

        seed_limit : typing.Optional[int]

        starts : typing.Optional[typing.Sequence[GraphStart]]

        text : typing.Optional[str]

        traversal_limit : typing.Optional[int]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        weights : typing.Optional[JointWeights]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContextJointResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/joint",
            method="POST",
            json={
                "collection": collection,
                "context_limit": context_limit,
                "direction": direction,
                "embedding": embedding,
                "filter": filter,
                "graph_limit": graph_limit,
                "limit": limit,
                "max_depth": max_depth,
                "query": query,
                "relationship_types": relationship_types,
                "seed_limit": seed_limit,
                "starts": convert_and_respect_annotation_metadata(
                    object_=starts, annotation=typing.Sequence[GraphStart], direction="write"
                ),
                "text": text,
                "traversal_limit": traversal_limit,
                "use_credits": use_credits,
                "vector_name": vector_name,
                "weights": convert_and_respect_annotation_metadata(
                    object_=weights, annotation=JointWeights, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextJointResponse,
                    parse_obj_as(
                        type_=ContextJointResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_rank_fusion(
        self,
        *,
        collection: str,
        start: GraphStart,
        idempotency_key: typing.Optional[str] = None,
        context_limit: typing.Optional[int] = OMIT,
        direction: typing.Optional[ContextGraphDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        graph_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        weights: typing.Optional[RankFusionWeights] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        start : GraphStart

        idempotency_key : typing.Optional[str]

        context_limit : typing.Optional[int]

        direction : typing.Optional[ContextGraphDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        graph_limit : typing.Optional[int]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        weights : typing.Optional[RankFusionWeights]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RankedResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/rank-fusion",
            method="POST",
            json={
                "collection": collection,
                "context_limit": context_limit,
                "direction": direction,
                "embedding": embedding,
                "filter": filter,
                "graph_limit": graph_limit,
                "limit": limit,
                "max_depth": max_depth,
                "relationship_types": relationship_types,
                "start": convert_and_respect_annotation_metadata(
                    object_=start, annotation=GraphStart, direction="write"
                ),
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
                "weights": convert_and_respect_annotation_metadata(
                    object_=weights, annotation=RankFusionWeights, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_text_hybrid(
        self,
        *,
        collection: str,
        query: str,
        idempotency_key: typing.Optional[str] = None,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        query : str

        idempotency_key : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        limit : typing.Optional[int]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RankedResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/text",
            method="POST",
            json={
                "collection": collection,
                "embedding": embedding,
                "limit": limit,
                "query": query,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_vector_first(
        self,
        *,
        collection: str,
        idempotency_key: typing.Optional[str] = None,
        context_limit: typing.Optional[int] = OMIT,
        direction: typing.Optional[ContextGraphDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        graph_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        idempotency_key : typing.Optional[str]

        context_limit : typing.Optional[int]

        direction : typing.Optional[ContextGraphDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        graph_limit : typing.Optional[int]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RankedResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/vector-first",
            method="POST",
            json={
                "collection": collection,
                "context_limit": context_limit,
                "direction": direction,
                "embedding": embedding,
                "filter": filter,
                "graph_limit": graph_limit,
                "limit": limit,
                "max_depth": max_depth,
                "relationship_types": relationship_types,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_get_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/onboarding",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_acknowledge_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/onboarding/acknowledge",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_dismiss_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/onboarding/dismiss",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_evaluate_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/onboarding/evaluate",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_refresh_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/onboarding/refresh",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_list_operations(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        collection_id: typing.Optional[str] = None,
        kind: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        collection_id : typing.Optional[str]

        kind : typing.Optional[str]

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationListResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/operations",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
                "collection_id": collection_id,
                "kind": kind,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationListResponse,
                    parse_obj_as(
                        type_=OperationListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_get_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        operation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/operations/{encode_path_param(operation_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_cancel_operation(
        self,
        operation_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        operation_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/operations/{encode_path_param(operation_id)}/cancel",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_retry_operation(
        self,
        operation_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        operation_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/context/operations/{encode_path_param(operation_id)}/retry",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_backfill_points(
        self,
        *,
        collection: str,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PointBatchResponse]:
        """
        Parameters
        ----------
        collection : str

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PointBatchResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/points/backfill",
            method="POST",
            json={
                "batch_size": batch_size,
                "collection": collection,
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
                    PointBatchResponse,
                    parse_obj_as(
                        type_=PointBatchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_bulk_delete_points(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PointBatchResponse]:
        """
        Parameters
        ----------
        collection : str

        source_keys : typing.Sequence[str]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PointBatchResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/points/bulk-delete",
            method="POST",
            json={
                "batch_size": batch_size,
                "collection": collection,
                "source_keys": source_keys,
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
                    PointBatchResponse,
                    parse_obj_as(
                        type_=PointBatchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_bulk_upsert_points(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PointBatchResponse]:
        """
        Parameters
        ----------
        collection : str

        source_keys : typing.Sequence[str]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PointBatchResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/points/bulk-upsert",
            method="POST",
            json={
                "batch_size": batch_size,
                "collection": collection,
                "source_keys": source_keys,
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
                    PointBatchResponse,
                    parse_obj_as(
                        type_=PointBatchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_set_payload(
        self,
        *,
        collection: str,
        payload: typing.Dict[str, typing.Any],
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PayloadMutationResponse]:
        """
        Parameters
        ----------
        collection : str

        payload : typing.Dict[str, typing.Any]

        source_keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PayloadMutationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/points/payload",
            method="PUT",
            json={
                "collection": collection,
                "payload": payload,
                "source_keys": source_keys,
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
                    PayloadMutationResponse,
                    parse_obj_as(
                        type_=PayloadMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_clear_payload(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PayloadMutationResponse]:
        """
        Parameters
        ----------
        collection : str

        source_keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PayloadMutationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/points/payload/clear",
            method="POST",
            json={
                "collection": collection,
                "source_keys": source_keys,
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
                    PayloadMutationResponse,
                    parse_obj_as(
                        type_=PayloadMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_delete_payload(
        self,
        *,
        collection: str,
        payload_keys: typing.Sequence[str],
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PayloadMutationResponse]:
        """
        Parameters
        ----------
        collection : str

        payload_keys : typing.Sequence[str]

        source_keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PayloadMutationResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/points/payload/delete",
            method="POST",
            json={
                "collection": collection,
                "payload_keys": payload_keys,
                "source_keys": source_keys,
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
                    PayloadMutationResponse,
                    parse_obj_as(
                        type_=PayloadMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_preflight(
        self,
        *,
        name: str,
        source: ContextSourceRequest,
        vector: ContextVectorRequest,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        index_kind: typing.Optional[ContextIndexKind] = OMIT,
        jsonb_filter_paths: typing.Optional[typing.Sequence[JsonbFilterPathRequest]] = OMIT,
        max_search_limit: typing.Optional[int] = OMIT,
        result_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PreflightResponse]:
        """
        Parameters
        ----------
        name : str

        source : ContextSourceRequest

        vector : ContextVectorRequest

        filter_columns : typing.Optional[typing.Sequence[str]]

        index_kind : typing.Optional[ContextIndexKind]

        jsonb_filter_paths : typing.Optional[typing.Sequence[JsonbFilterPathRequest]]

        max_search_limit : typing.Optional[int]

        result_columns : typing.Optional[typing.Sequence[str]]

        text_column : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PreflightResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/preflight",
            method="POST",
            json={
                "filter_columns": filter_columns,
                "index_kind": index_kind,
                "jsonb_filter_paths": convert_and_respect_annotation_metadata(
                    object_=jsonb_filter_paths, annotation=typing.Sequence[JsonbFilterPathRequest], direction="write"
                ),
                "max_search_limit": max_search_limit,
                "name": name,
                "result_columns": result_columns,
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=ContextSourceRequest, direction="write"
                ),
                "text_column": text_column,
                "vector": convert_and_respect_annotation_metadata(
                    object_=vector, annotation=ContextVectorRequest, direction="write"
                ),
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
                    PreflightResponse,
                    parse_obj_as(
                        type_=PreflightResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_execute_query(
        self,
        *,
        collection: str,
        plan: ContextQueryPlan,
        idempotency_key: typing.Optional[str] = None,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[QueryExecutionResponse]:
        """
        Parameters
        ----------
        collection : str

        plan : ContextQueryPlan

        idempotency_key : typing.Optional[str]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[QueryExecutionResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/query/execute",
            method="POST",
            json={
                "collection": collection,
                "plan": convert_and_respect_annotation_metadata(
                    object_=plan, annotation=ContextQueryPlan, direction="write"
                ),
                "use_credits": use_credits,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueryExecutionResponse,
                    parse_obj_as(
                        type_=QueryExecutionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_explain_query(
        self, *, collection: str, text_column: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[QueryExplainResponse]:
        """
        Parameters
        ----------
        collection : str

        text_column : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[QueryExplainResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/query/explain",
            method="POST",
            json={
                "collection": collection,
                "text_column": text_column,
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
                    QueryExplainResponse,
                    parse_obj_as(
                        type_=QueryExplainResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_recall_check(
        self,
        *,
        collection: str,
        embedding: typing.Sequence[float],
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        minimum_recall: typing.Optional[float] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RecallCheckResponse]:
        """
        Parameters
        ----------
        collection : str

        embedding : typing.Sequence[float]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        minimum_recall : typing.Optional[float]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RecallCheckResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/recall-check",
            method="POST",
            json={
                "collection": collection,
                "embedding": embedding,
                "filter": filter,
                "limit": limit,
                "minimum_recall": minimum_recall,
                "vector_name": vector_name,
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
                    RecallCheckResponse,
                    parse_obj_as(
                        type_=RecallCheckResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_recommend(
        self,
        *,
        collection: str,
        limit: typing.Optional[int] = OMIT,
        negative_point_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        negative_vectors: typing.Optional[typing.Sequence[typing.Sequence[float]]] = OMIT,
        positive_point_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        positive_vectors: typing.Optional[typing.Sequence[typing.Sequence[float]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PgContextScoredResponse]:
        """
        Parameters
        ----------
        collection : str

        limit : typing.Optional[int]

        negative_point_ids : typing.Optional[typing.Sequence[int]]

        negative_vectors : typing.Optional[typing.Sequence[typing.Sequence[float]]]

        positive_point_ids : typing.Optional[typing.Sequence[int]]

        positive_vectors : typing.Optional[typing.Sequence[typing.Sequence[float]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PgContextScoredResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/recommend",
            method="POST",
            json={
                "collection": collection,
                "limit": limit,
                "negative_point_ids": negative_point_ids,
                "negative_vectors": negative_vectors,
                "positive_point_ids": positive_point_ids,
                "positive_vectors": positive_vectors,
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
                    PgContextScoredResponse,
                    parse_obj_as(
                        type_=PgContextScoredResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_search(
        self,
        *,
        collection: str,
        idempotency_key: typing.Optional[str] = None,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        idempotency_key : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RankedResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/search",
            method="POST",
            json={
                "collection": collection,
                "embedding": embedding,
                "filter": filter,
                "limit": limit,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_candidate_search(
        self,
        *,
        candidate_point_ids: typing.Sequence[int],
        collection: str,
        idempotency_key: typing.Optional[str] = None,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PgContextScoredResponse]:
        """
        Parameters
        ----------
        candidate_point_ids : typing.Sequence[int]

        collection : str

        idempotency_key : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PgContextScoredResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/search/candidates",
            method="POST",
            json={
                "candidate_point_ids": candidate_point_ids,
                "collection": collection,
                "embedding": embedding,
                "filter": filter,
                "limit": limit,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PgContextScoredResponse,
                    parse_obj_as(
                        type_=PgContextScoredResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_discover_points(
        self,
        *,
        collection: str,
        context_point_ids: typing.Sequence[int],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PgContextScoredResponse]:
        """
        Parameters
        ----------
        collection : str

        context_point_ids : typing.Sequence[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PgContextScoredResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/search/discover",
            method="POST",
            json={
                "collection": collection,
                "context_point_ids": context_point_ids,
                "limit": limit,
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
                    PgContextScoredResponse,
                    parse_obj_as(
                        type_=PgContextScoredResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_context_raw_vector_search(
        self,
        *,
        metric: RawVectorSearchRequestMetric,
        point_ids: typing.Sequence[int],
        query: typing.Sequence[float],
        vectors: typing.Sequence[typing.Sequence[float]],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RawVectorSearchResponse]:
        """
        Parameters
        ----------
        metric : RawVectorSearchRequestMetric

        point_ids : typing.Sequence[int]

        query : typing.Sequence[float]

        vectors : typing.Sequence[typing.Sequence[float]]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RawVectorSearchResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/context/search/raw",
            method="POST",
            json={
                "limit": limit,
                "metric": metric,
                "point_ids": point_ids,
                "query": query,
                "vectors": vectors,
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
                    RawVectorSearchResponse,
                    parse_obj_as(
                        type_=RawVectorSearchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawContextClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def runtime_context_list_collection_aliases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CollectionAliasListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionAliasListResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/aliases",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionAliasListResponse,
                    parse_obj_as(
                        type_=CollectionAliasListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_create_collection_alias(
        self, *, alias_name: str, target_collection_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CollectionAliasResponse]:
        """
        Parameters
        ----------
        alias_name : str

        target_collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionAliasResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/aliases",
            method="POST",
            json={
                "alias_name": alias_name,
                "target_collection_name": target_collection_name,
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
                    CollectionAliasResponse,
                    parse_obj_as(
                        type_=CollectionAliasResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_drop_collection_alias(
        self, alias_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CollectionAliasDropResponse]:
        """
        Parameters
        ----------
        alias_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionAliasDropResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/aliases/{encode_path_param(alias_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionAliasDropResponse,
                    parse_obj_as(
                        type_=CollectionAliasDropResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CapabilitiesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CapabilitiesResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/capabilities",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CapabilitiesResponse,
                    parse_obj_as(
                        type_=CapabilitiesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_list_collections(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CollectionListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionListResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/collections",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionListResponse,
                    parse_obj_as(
                        type_=CollectionListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_create_collection(
        self,
        *,
        name: str,
        source: ContextSourceRequest,
        vector: ContextVectorRequest,
        idempotency_key: typing.Optional[str] = None,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        index_kind: typing.Optional[ContextIndexKind] = OMIT,
        jsonb_filter_paths: typing.Optional[typing.Sequence[JsonbFilterPathRequest]] = OMIT,
        max_search_limit: typing.Optional[int] = OMIT,
        result_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        name : str

        source : ContextSourceRequest

        vector : ContextVectorRequest

        idempotency_key : typing.Optional[str]

        filter_columns : typing.Optional[typing.Sequence[str]]

        index_kind : typing.Optional[ContextIndexKind]

        jsonb_filter_paths : typing.Optional[typing.Sequence[JsonbFilterPathRequest]]

        max_search_limit : typing.Optional[int]

        result_columns : typing.Optional[typing.Sequence[str]]

        text_column : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/collections",
            method="POST",
            json={
                "filter_columns": filter_columns,
                "index_kind": index_kind,
                "jsonb_filter_paths": convert_and_respect_annotation_metadata(
                    object_=jsonb_filter_paths, annotation=typing.Sequence[JsonbFilterPathRequest], direction="write"
                ),
                "max_search_limit": max_search_limit,
                "name": name,
                "result_columns": result_columns,
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=ContextSourceRequest, direction="write"
                ),
                "text_column": text_column,
                "vector": convert_and_respect_annotation_metadata(
                    object_=vector, annotation=ContextVectorRequest, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_embedding_migrations(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EmbeddingMigrationsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmbeddingMigrationsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/embedding-migrations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmbeddingMigrationsResponse,
                    parse_obj_as(
                        type_=EmbeddingMigrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_create_embedding_migration(
        self,
        collection_name: str,
        *,
        collection: str,
        source_model_name: str,
        source_model_version: str,
        target_model_name: str,
        target_model_version: str,
        total_points: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EmbeddingMigrationsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        collection : str

        source_model_name : str

        source_model_version : str

        target_model_name : str

        target_model_version : str

        total_points : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmbeddingMigrationsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/embedding-migrations",
            method="POST",
            json={
                "collection": collection,
                "source_model_name": source_model_name,
                "source_model_version": source_model_version,
                "target_model_name": target_model_name,
                "target_model_version": target_model_version,
                "total_points": total_points,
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
                    EmbeddingMigrationsResponse,
                    parse_obj_as(
                        type_=EmbeddingMigrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_update_embedding_migration(
        self,
        collection_name: str,
        migration_id: int,
        *,
        processed_points: int,
        status: UpdateEmbeddingMigrationRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EmbeddingMigrationsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        migration_id : int

        processed_points : int

        status : UpdateEmbeddingMigrationRequestStatus

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmbeddingMigrationsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/embedding-migrations/{encode_path_param(migration_id)}",
            method="PATCH",
            json={
                "processed_points": processed_points,
                "status": status,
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
                    EmbeddingMigrationsResponse,
                    parse_obj_as(
                        type_=EmbeddingMigrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_index_advisor(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IndexAdvisorResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IndexAdvisorResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/index-advisor",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IndexAdvisorResponse,
                    parse_obj_as(
                        type_=IndexAdvisorResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_index_diagnostics(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IndexDiagnosticsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IndexDiagnosticsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/indexes/{encode_path_param(index_name)}/diagnostics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IndexDiagnosticsResponse,
                    parse_obj_as(
                        type_=IndexDiagnosticsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_estimate_index_memory(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IndexMemoryEstimateResponse]:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IndexMemoryEstimateResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/indexes/{encode_path_param(index_name)}/memory-estimate",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IndexMemoryEstimateResponse,
                    parse_obj_as(
                        type_=IndexMemoryEstimateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_index_status(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IndexStatusResponse]:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IndexStatusResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/indexes/{encode_path_param(index_name)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IndexStatusResponse,
                    parse_obj_as(
                        type_=IndexStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_vacuum_advice(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VacuumAdviceResponse]:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VacuumAdviceResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/indexes/{encode_path_param(index_name)}/vacuum-advice",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VacuumAdviceResponse,
                    parse_obj_as(
                        type_=VacuumAdviceResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_collection_info(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PgContextCollectionInfoResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PgContextCollectionInfoResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PgContextCollectionInfoResponse,
                    parse_obj_as(
                        type_=PgContextCollectionInfoResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_collection_limits(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CollectionLimitsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionLimitsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/limits",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionLimitsResponse,
                    parse_obj_as(
                        type_=CollectionLimitsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_configure_collection_limits(
        self,
        collection_name: str,
        *,
        strict_mode: bool,
        max_candidate_budget: typing.Optional[int] = OMIT,
        max_dimensions: typing.Optional[int] = OMIT,
        max_filter_nodes: typing.Optional[int] = OMIT,
        max_index_memory_bytes: typing.Optional[int] = OMIT,
        max_points: typing.Optional[int] = OMIT,
        max_search_limit: typing.Optional[int] = OMIT,
        max_vectors: typing.Optional[int] = OMIT,
        query_timeout_ms: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CollectionLimitsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        strict_mode : bool

        max_candidate_budget : typing.Optional[int]

        max_dimensions : typing.Optional[int]

        max_filter_nodes : typing.Optional[int]

        max_index_memory_bytes : typing.Optional[int]

        max_points : typing.Optional[int]

        max_search_limit : typing.Optional[int]

        max_vectors : typing.Optional[int]

        query_timeout_ms : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionLimitsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/limits",
            method="PATCH",
            json={
                "max_candidate_budget": max_candidate_budget,
                "max_dimensions": max_dimensions,
                "max_filter_nodes": max_filter_nodes,
                "max_index_memory_bytes": max_index_memory_bytes,
                "max_points": max_points,
                "max_search_limit": max_search_limit,
                "max_vectors": max_vectors,
                "query_timeout_ms": query_timeout_ms,
                "strict_mode": strict_mode,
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
                    CollectionLimitsResponse,
                    parse_obj_as(
                        type_=CollectionLimitsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_model_versions(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ModelVersionsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelVersionsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/model-versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelVersionsResponse,
                    parse_obj_as(
                        type_=ModelVersionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_register_model_version(
        self,
        collection_name: str,
        *,
        collection: str,
        dimensions: int,
        metric: RegisterModelVersionRequestMetric,
        model_name: str,
        model_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ModelVersionsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        collection : str

        dimensions : int

        metric : RegisterModelVersionRequestMetric

        model_name : str

        model_version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelVersionsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/model-versions",
            method="POST",
            json={
                "collection": collection,
                "dimensions": dimensions,
                "metric": metric,
                "model_name": model_name,
                "model_version": model_version,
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
                    ModelVersionsResponse,
                    parse_obj_as(
                        type_=ModelVersionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_optimization_status(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OptimizationStatusResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OptimizationStatusResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/optimization-status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OptimizationStatusResponse,
                    parse_obj_as(
                        type_=OptimizationStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_query_cohort_stats(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[QueryCohortStatsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[QueryCohortStatsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/query-cohort-stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueryCohortStatsResponse,
                    parse_obj_as(
                        type_=QueryCohortStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_query_execution_stats(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[QueryExecutionStatsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[QueryExecutionStatsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/query-execution-stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueryExecutionStatsResponse,
                    parse_obj_as(
                        type_=QueryExecutionStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_telemetry(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TelemetryResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TelemetryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/telemetry",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TelemetryResponse,
                    parse_obj_as(
                        type_=TelemetryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_collection_vectors(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CollectionVectorsResponse]:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionVectorsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/vectors",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionVectorsResponse,
                    parse_obj_as(
                        type_=CollectionVectorsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_configure_vector(
        self,
        collection_name: str,
        vector_name: str,
        *,
        hnsw_options: typing.Dict[str, typing.Any],
        quantization_options: typing.Dict[str, typing.Any],
        status: VectorConfigureRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VectorConfigureResponse]:
        """
        Parameters
        ----------
        collection_name : str

        vector_name : str

        hnsw_options : typing.Dict[str, typing.Any]

        quantization_options : typing.Dict[str, typing.Any]

        status : VectorConfigureRequestStatus

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorConfigureResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/by-name/{encode_path_param(collection_name)}/vectors/{encode_path_param(vector_name)}",
            method="PATCH",
            json={
                "hnsw_options": hnsw_options,
                "quantization_options": quantization_options,
                "status": status,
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
                    VectorConfigureResponse,
                    parse_obj_as(
                        type_=VectorConfigureResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_get_collection(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CollectionGetResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionGetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionGetResponse,
                    parse_obj_as(
                        type_=CollectionGetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_delete_collection(
        self,
        collection_id: str,
        *,
        confirm_collection_id: str,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        confirm_collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}",
            method="DELETE",
            json={
                "confirm_collection_id": confirm_collection_id,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_update_collection(
        self,
        collection_id: str,
        *,
        request: RuntimeContextUpdateCollectionRequestBody,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        request : RuntimeContextUpdateCollectionRequestBody

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}",
            method="PATCH",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=RuntimeContextUpdateCollectionRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_get_diagnostics(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DiagnosticsResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DiagnosticsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/diagnostics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiagnosticsResponse,
                    parse_obj_as(
                        type_=DiagnosticsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_list_filters(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FilterListResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FilterListResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/filters",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FilterListResponse,
                    parse_obj_as(
                        type_=FilterListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_add_filter_column(
        self,
        collection_id: str,
        *,
        column: str,
        key: str,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        column : str

        key : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/filters/columns",
            method="POST",
            json={
                "column": column,
                "key": key,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_add_filter_jsonb_path(
        self,
        collection_id: str,
        *,
        column: str,
        key: str,
        path: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        column : str

        key : str

        path : typing.Sequence[str]

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/filters/jsonb-paths",
            method="POST",
            json={
                "column": column,
                "key": key,
                "path": path,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_scroll_points(
        self,
        collection_id: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PointScrollResponse]:
        """
        Parameters
        ----------
        collection_id : str

        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PointScrollResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointScrollResponse,
                    parse_obj_as(
                        type_=PointScrollResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_delete_points(
        self,
        collection_id: str,
        *,
        source_keys: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PointMutationResponse]:
        """
        Parameters
        ----------
        collection_id : str

        source_keys : typing.Sequence[str]

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PointMutationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points/delete",
            method="POST",
            json={
                "source_keys": source_keys,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointMutationResponse,
                    parse_obj_as(
                        type_=PointMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_reconcile_points(
        self,
        collection_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points/reconcile",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_get_point_status(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PointStatusResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PointStatusResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointStatusResponse,
                    parse_obj_as(
                        type_=PointStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_upsert_points(
        self,
        collection_id: str,
        *,
        source_keys: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PointMutationResponse]:
        """
        Parameters
        ----------
        collection_id : str

        source_keys : typing.Sequence[str]

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PointMutationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/points/upsert",
            method="POST",
            json={
                "source_keys": source_keys,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointMutationResponse,
                    parse_obj_as(
                        type_=PointMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_reindex_collection(
        self,
        collection_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/reindex",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_get_status(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CollectionStatusResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CollectionStatusResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CollectionStatusResponse,
                    parse_obj_as(
                        type_=CollectionStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_add_vector(
        self,
        collection_id: str,
        *,
        dimensions: int,
        idempotency_key: typing.Optional[str] = None,
        column_name: typing.Optional[str] = OMIT,
        index_kind: typing.Optional[ContextIndexKind] = OMIT,
        metric: typing.Optional[ContextMetric] = OMIT,
        mode: typing.Optional[ContextVectorCreateRequestMode] = OMIT,
        name: typing.Optional[str] = OMIT,
        set_default: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        collection_id : str

        dimensions : int

        idempotency_key : typing.Optional[str]

        column_name : typing.Optional[str]

        index_kind : typing.Optional[ContextIndexKind]

        metric : typing.Optional[ContextMetric]

        mode : typing.Optional[ContextVectorCreateRequestMode]

        name : typing.Optional[str]

        set_default : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/vectors",
            method="POST",
            json={
                "column_name": column_name,
                "dimensions": dimensions,
                "index_kind": index_kind,
                "metric": metric,
                "mode": mode,
                "name": name,
                "set_default": set_default,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_verify_collection(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerificationResponse]:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerificationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/collections/{encode_path_param(collection_id)}/verify",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerificationResponse,
                    parse_obj_as(
                        type_=VerificationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_count(
        self,
        *,
        collection: str,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CountResponse]:
        """
        Parameters
        ----------
        collection : str

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CountResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/count",
            method="POST",
            json={
                "collection": collection,
                "filter": filter,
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
                    CountResponse,
                    parse_obj_as(
                        type_=CountResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_discover(
        self,
        *,
        schema_names: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DiscoveryResponse]:
        """
        Parameters
        ----------
        schema_names : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DiscoveryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/discover",
            method="POST",
            json={
                "schema_names": schema_names,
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
                    DiscoveryResponse,
                    parse_obj_as(
                        type_=DiscoveryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_explore(
        self,
        *,
        collection: str,
        context_point_ids: typing.Sequence[int],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PgContextScoredResponse]:
        """
        Parameters
        ----------
        collection : str

        context_point_ids : typing.Sequence[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PgContextScoredResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/explore",
            method="POST",
            json={
                "collection": collection,
                "context_point_ids": context_point_ids,
                "limit": limit,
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
                    PgContextScoredResponse,
                    parse_obj_as(
                        type_=PgContextScoredResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_facets(
        self,
        *,
        collection: str,
        field: str,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FacetsResponse]:
        """
        Parameters
        ----------
        collection : str

        field : str

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FacetsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/facets",
            method="POST",
            json={
                "collection": collection,
                "field": field,
                "filter": filter,
                "limit": limit,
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
                    FacetsResponse,
                    parse_obj_as(
                        type_=FacetsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_grouped_search(
        self,
        *,
        collection: str,
        group_by: str,
        idempotency_key: typing.Optional[str] = None,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        group_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        group_by : str

        idempotency_key : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        group_limit : typing.Optional[int]

        limit : typing.Optional[int]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RankedResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/grouped-search",
            method="POST",
            json={
                "collection": collection,
                "embedding": embedding,
                "group_by": group_by,
                "group_limit": group_limit,
                "limit": limit,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_graph_first(
        self,
        *,
        collection: str,
        start: GraphStart,
        idempotency_key: typing.Optional[str] = None,
        direction: typing.Optional[ContextGraphDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        graph_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        start : GraphStart

        idempotency_key : typing.Optional[str]

        direction : typing.Optional[ContextGraphDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        graph_limit : typing.Optional[int]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RankedResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/graph-first",
            method="POST",
            json={
                "collection": collection,
                "direction": direction,
                "embedding": embedding,
                "filter": filter,
                "graph_limit": graph_limit,
                "limit": limit,
                "max_depth": max_depth,
                "relationship_types": relationship_types,
                "start": convert_and_respect_annotation_metadata(
                    object_=start, annotation=GraphStart, direction="write"
                ),
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_joint(
        self,
        *,
        collection: str,
        idempotency_key: typing.Optional[str] = None,
        context_limit: typing.Optional[int] = OMIT,
        direction: typing.Optional[ContextGraphDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        graph_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        query: typing.Optional[str] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        seed_limit: typing.Optional[int] = OMIT,
        starts: typing.Optional[typing.Sequence[GraphStart]] = OMIT,
        text: typing.Optional[str] = OMIT,
        traversal_limit: typing.Optional[int] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        weights: typing.Optional[JointWeights] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContextJointResponse]:
        """
        Parameters
        ----------
        collection : str

        idempotency_key : typing.Optional[str]

        context_limit : typing.Optional[int]

        direction : typing.Optional[ContextGraphDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        graph_limit : typing.Optional[int]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        query : typing.Optional[str]

        relationship_types : typing.Optional[typing.Sequence[str]]

        seed_limit : typing.Optional[int]

        starts : typing.Optional[typing.Sequence[GraphStart]]

        text : typing.Optional[str]

        traversal_limit : typing.Optional[int]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        weights : typing.Optional[JointWeights]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContextJointResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/joint",
            method="POST",
            json={
                "collection": collection,
                "context_limit": context_limit,
                "direction": direction,
                "embedding": embedding,
                "filter": filter,
                "graph_limit": graph_limit,
                "limit": limit,
                "max_depth": max_depth,
                "query": query,
                "relationship_types": relationship_types,
                "seed_limit": seed_limit,
                "starts": convert_and_respect_annotation_metadata(
                    object_=starts, annotation=typing.Sequence[GraphStart], direction="write"
                ),
                "text": text,
                "traversal_limit": traversal_limit,
                "use_credits": use_credits,
                "vector_name": vector_name,
                "weights": convert_and_respect_annotation_metadata(
                    object_=weights, annotation=JointWeights, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextJointResponse,
                    parse_obj_as(
                        type_=ContextJointResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_rank_fusion(
        self,
        *,
        collection: str,
        start: GraphStart,
        idempotency_key: typing.Optional[str] = None,
        context_limit: typing.Optional[int] = OMIT,
        direction: typing.Optional[ContextGraphDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        graph_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        weights: typing.Optional[RankFusionWeights] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        start : GraphStart

        idempotency_key : typing.Optional[str]

        context_limit : typing.Optional[int]

        direction : typing.Optional[ContextGraphDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        graph_limit : typing.Optional[int]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        weights : typing.Optional[RankFusionWeights]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RankedResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/rank-fusion",
            method="POST",
            json={
                "collection": collection,
                "context_limit": context_limit,
                "direction": direction,
                "embedding": embedding,
                "filter": filter,
                "graph_limit": graph_limit,
                "limit": limit,
                "max_depth": max_depth,
                "relationship_types": relationship_types,
                "start": convert_and_respect_annotation_metadata(
                    object_=start, annotation=GraphStart, direction="write"
                ),
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
                "weights": convert_and_respect_annotation_metadata(
                    object_=weights, annotation=RankFusionWeights, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_text_hybrid(
        self,
        *,
        collection: str,
        query: str,
        idempotency_key: typing.Optional[str] = None,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        query : str

        idempotency_key : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        limit : typing.Optional[int]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RankedResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/text",
            method="POST",
            json={
                "collection": collection,
                "embedding": embedding,
                "limit": limit,
                "query": query,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_vector_first(
        self,
        *,
        collection: str,
        idempotency_key: typing.Optional[str] = None,
        context_limit: typing.Optional[int] = OMIT,
        direction: typing.Optional[ContextGraphDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        graph_limit: typing.Optional[int] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        idempotency_key : typing.Optional[str]

        context_limit : typing.Optional[int]

        direction : typing.Optional[ContextGraphDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        graph_limit : typing.Optional[int]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RankedResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/hybrid/vector-first",
            method="POST",
            json={
                "collection": collection,
                "context_limit": context_limit,
                "direction": direction,
                "embedding": embedding,
                "filter": filter,
                "graph_limit": graph_limit,
                "limit": limit,
                "max_depth": max_depth,
                "relationship_types": relationship_types,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_get_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/onboarding",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_acknowledge_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/onboarding/acknowledge",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_dismiss_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/onboarding/dismiss",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_evaluate_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/onboarding/evaluate",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_refresh_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ContextOnboardingResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContextOnboardingResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/onboarding/refresh",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContextOnboardingResponse,
                    parse_obj_as(
                        type_=ContextOnboardingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_list_operations(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        collection_id: typing.Optional[str] = None,
        kind: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        collection_id : typing.Optional[str]

        kind : typing.Optional[str]

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationListResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/operations",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
                "collection_id": collection_id,
                "kind": kind,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationListResponse,
                    parse_obj_as(
                        type_=OperationListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_get_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        operation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/operations/{encode_path_param(operation_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_cancel_operation(
        self,
        operation_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        operation_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/operations/{encode_path_param(operation_id)}/cancel",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_retry_operation(
        self,
        operation_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OperationEnvelope]:
        """
        Parameters
        ----------
        operation_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationEnvelope]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/context/operations/{encode_path_param(operation_id)}/retry",
            method="POST",
            json={},
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationEnvelope,
                    parse_obj_as(
                        type_=OperationEnvelope,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_backfill_points(
        self,
        *,
        collection: str,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PointBatchResponse]:
        """
        Parameters
        ----------
        collection : str

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PointBatchResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/points/backfill",
            method="POST",
            json={
                "batch_size": batch_size,
                "collection": collection,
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
                    PointBatchResponse,
                    parse_obj_as(
                        type_=PointBatchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_bulk_delete_points(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PointBatchResponse]:
        """
        Parameters
        ----------
        collection : str

        source_keys : typing.Sequence[str]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PointBatchResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/points/bulk-delete",
            method="POST",
            json={
                "batch_size": batch_size,
                "collection": collection,
                "source_keys": source_keys,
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
                    PointBatchResponse,
                    parse_obj_as(
                        type_=PointBatchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_bulk_upsert_points(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PointBatchResponse]:
        """
        Parameters
        ----------
        collection : str

        source_keys : typing.Sequence[str]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PointBatchResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/points/bulk-upsert",
            method="POST",
            json={
                "batch_size": batch_size,
                "collection": collection,
                "source_keys": source_keys,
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
                    PointBatchResponse,
                    parse_obj_as(
                        type_=PointBatchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_set_payload(
        self,
        *,
        collection: str,
        payload: typing.Dict[str, typing.Any],
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PayloadMutationResponse]:
        """
        Parameters
        ----------
        collection : str

        payload : typing.Dict[str, typing.Any]

        source_keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PayloadMutationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/points/payload",
            method="PUT",
            json={
                "collection": collection,
                "payload": payload,
                "source_keys": source_keys,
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
                    PayloadMutationResponse,
                    parse_obj_as(
                        type_=PayloadMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_clear_payload(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PayloadMutationResponse]:
        """
        Parameters
        ----------
        collection : str

        source_keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PayloadMutationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/points/payload/clear",
            method="POST",
            json={
                "collection": collection,
                "source_keys": source_keys,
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
                    PayloadMutationResponse,
                    parse_obj_as(
                        type_=PayloadMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_delete_payload(
        self,
        *,
        collection: str,
        payload_keys: typing.Sequence[str],
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PayloadMutationResponse]:
        """
        Parameters
        ----------
        collection : str

        payload_keys : typing.Sequence[str]

        source_keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PayloadMutationResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/points/payload/delete",
            method="POST",
            json={
                "collection": collection,
                "payload_keys": payload_keys,
                "source_keys": source_keys,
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
                    PayloadMutationResponse,
                    parse_obj_as(
                        type_=PayloadMutationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_preflight(
        self,
        *,
        name: str,
        source: ContextSourceRequest,
        vector: ContextVectorRequest,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        index_kind: typing.Optional[ContextIndexKind] = OMIT,
        jsonb_filter_paths: typing.Optional[typing.Sequence[JsonbFilterPathRequest]] = OMIT,
        max_search_limit: typing.Optional[int] = OMIT,
        result_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PreflightResponse]:
        """
        Parameters
        ----------
        name : str

        source : ContextSourceRequest

        vector : ContextVectorRequest

        filter_columns : typing.Optional[typing.Sequence[str]]

        index_kind : typing.Optional[ContextIndexKind]

        jsonb_filter_paths : typing.Optional[typing.Sequence[JsonbFilterPathRequest]]

        max_search_limit : typing.Optional[int]

        result_columns : typing.Optional[typing.Sequence[str]]

        text_column : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PreflightResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/preflight",
            method="POST",
            json={
                "filter_columns": filter_columns,
                "index_kind": index_kind,
                "jsonb_filter_paths": convert_and_respect_annotation_metadata(
                    object_=jsonb_filter_paths, annotation=typing.Sequence[JsonbFilterPathRequest], direction="write"
                ),
                "max_search_limit": max_search_limit,
                "name": name,
                "result_columns": result_columns,
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=ContextSourceRequest, direction="write"
                ),
                "text_column": text_column,
                "vector": convert_and_respect_annotation_metadata(
                    object_=vector, annotation=ContextVectorRequest, direction="write"
                ),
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
                    PreflightResponse,
                    parse_obj_as(
                        type_=PreflightResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_execute_query(
        self,
        *,
        collection: str,
        plan: ContextQueryPlan,
        idempotency_key: typing.Optional[str] = None,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[QueryExecutionResponse]:
        """
        Parameters
        ----------
        collection : str

        plan : ContextQueryPlan

        idempotency_key : typing.Optional[str]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[QueryExecutionResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/query/execute",
            method="POST",
            json={
                "collection": collection,
                "plan": convert_and_respect_annotation_metadata(
                    object_=plan, annotation=ContextQueryPlan, direction="write"
                ),
                "use_credits": use_credits,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    QueryExecutionResponse,
                    parse_obj_as(
                        type_=QueryExecutionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_explain_query(
        self, *, collection: str, text_column: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[QueryExplainResponse]:
        """
        Parameters
        ----------
        collection : str

        text_column : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[QueryExplainResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/query/explain",
            method="POST",
            json={
                "collection": collection,
                "text_column": text_column,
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
                    QueryExplainResponse,
                    parse_obj_as(
                        type_=QueryExplainResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_recall_check(
        self,
        *,
        collection: str,
        embedding: typing.Sequence[float],
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        minimum_recall: typing.Optional[float] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RecallCheckResponse]:
        """
        Parameters
        ----------
        collection : str

        embedding : typing.Sequence[float]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        minimum_recall : typing.Optional[float]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RecallCheckResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/recall-check",
            method="POST",
            json={
                "collection": collection,
                "embedding": embedding,
                "filter": filter,
                "limit": limit,
                "minimum_recall": minimum_recall,
                "vector_name": vector_name,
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
                    RecallCheckResponse,
                    parse_obj_as(
                        type_=RecallCheckResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_recommend(
        self,
        *,
        collection: str,
        limit: typing.Optional[int] = OMIT,
        negative_point_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        negative_vectors: typing.Optional[typing.Sequence[typing.Sequence[float]]] = OMIT,
        positive_point_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        positive_vectors: typing.Optional[typing.Sequence[typing.Sequence[float]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PgContextScoredResponse]:
        """
        Parameters
        ----------
        collection : str

        limit : typing.Optional[int]

        negative_point_ids : typing.Optional[typing.Sequence[int]]

        negative_vectors : typing.Optional[typing.Sequence[typing.Sequence[float]]]

        positive_point_ids : typing.Optional[typing.Sequence[int]]

        positive_vectors : typing.Optional[typing.Sequence[typing.Sequence[float]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PgContextScoredResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/recommend",
            method="POST",
            json={
                "collection": collection,
                "limit": limit,
                "negative_point_ids": negative_point_ids,
                "negative_vectors": negative_vectors,
                "positive_point_ids": positive_point_ids,
                "positive_vectors": positive_vectors,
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
                    PgContextScoredResponse,
                    parse_obj_as(
                        type_=PgContextScoredResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_search(
        self,
        *,
        collection: str,
        idempotency_key: typing.Optional[str] = None,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RankedResponse]:
        """
        Parameters
        ----------
        collection : str

        idempotency_key : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RankedResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/search",
            method="POST",
            json={
                "collection": collection,
                "embedding": embedding,
                "filter": filter,
                "limit": limit,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RankedResponse,
                    parse_obj_as(
                        type_=RankedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_candidate_search(
        self,
        *,
        candidate_point_ids: typing.Sequence[int],
        collection: str,
        idempotency_key: typing.Optional[str] = None,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PgContextScoredResponse]:
        """
        Parameters
        ----------
        candidate_point_ids : typing.Sequence[int]

        collection : str

        idempotency_key : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PgContextScoredResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/search/candidates",
            method="POST",
            json={
                "candidate_point_ids": candidate_point_ids,
                "collection": collection,
                "embedding": embedding,
                "filter": filter,
                "limit": limit,
                "text": text,
                "use_credits": use_credits,
                "vector_name": vector_name,
            },
            headers={
                "content-type": "application/json",
                "idempotency-key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PgContextScoredResponse,
                    parse_obj_as(
                        type_=PgContextScoredResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_discover_points(
        self,
        *,
        collection: str,
        context_point_ids: typing.Sequence[int],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PgContextScoredResponse]:
        """
        Parameters
        ----------
        collection : str

        context_point_ids : typing.Sequence[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PgContextScoredResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/search/discover",
            method="POST",
            json={
                "collection": collection,
                "context_point_ids": context_point_ids,
                "limit": limit,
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
                    PgContextScoredResponse,
                    parse_obj_as(
                        type_=PgContextScoredResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_context_raw_vector_search(
        self,
        *,
        metric: RawVectorSearchRequestMetric,
        point_ids: typing.Sequence[int],
        query: typing.Sequence[float],
        vectors: typing.Sequence[typing.Sequence[float]],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RawVectorSearchResponse]:
        """
        Parameters
        ----------
        metric : RawVectorSearchRequestMetric

        point_ids : typing.Sequence[int]

        query : typing.Sequence[float]

        vectors : typing.Sequence[typing.Sequence[float]]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RawVectorSearchResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/context/search/raw",
            method="POST",
            json={
                "limit": limit,
                "metric": metric,
                "point_ids": point_ids,
                "query": query,
                "vectors": vectors,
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
                    RawVectorSearchResponse,
                    parse_obj_as(
                        type_=RawVectorSearchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
