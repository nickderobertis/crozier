

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawContextClient, RawContextClient
from .types.context_vector_create_request_mode import ContextVectorCreateRequestMode
from .types.raw_vector_search_request_metric import RawVectorSearchRequestMetric
from .types.register_model_version_request_metric import RegisterModelVersionRequestMetric
from .types.runtime_context_update_collection_request_body import RuntimeContextUpdateCollectionRequestBody
from .types.update_embedding_migration_request_status import UpdateEmbeddingMigrationRequestStatus
from .types.vector_configure_request_status import VectorConfigureRequestStatus


OMIT = typing.cast(typing.Any, ...)


class ContextClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContextClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContextClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContextClient
        """
        return self._raw_client

    def runtime_context_list_collection_aliases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionAliasListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionAliasListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_list_collection_aliases()
        """
        _response = self._raw_client.runtime_context_list_collection_aliases(request_options=request_options)
        return _response.data

    def runtime_context_create_collection_alias(
        self, *, alias_name: str, target_collection_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionAliasResponse:
        """
        Parameters
        ----------
        alias_name : str

        target_collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionAliasResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_create_collection_alias(
            alias_name="alias_name",
            target_collection_name="target_collection_name",
        )
        """
        _response = self._raw_client.runtime_context_create_collection_alias(
            alias_name=alias_name, target_collection_name=target_collection_name, request_options=request_options
        )
        return _response.data

    def runtime_context_drop_collection_alias(
        self, alias_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionAliasDropResponse:
        """
        Parameters
        ----------
        alias_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionAliasDropResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_drop_collection_alias(
            alias_name="alias_name",
        )
        """
        _response = self._raw_client.runtime_context_drop_collection_alias(alias_name, request_options=request_options)
        return _response.data

    def runtime_context_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CapabilitiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilitiesResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_capabilities()
        """
        _response = self._raw_client.runtime_context_capabilities(request_options=request_options)
        return _response.data

    def runtime_context_list_collections(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CollectionListResponse:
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
        CollectionListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_list_collections()
        """
        _response = self._raw_client.runtime_context_list_collections(
            limit=limit, cursor=cursor, status=status, request_options=request_options
        )
        return _response.data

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
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import (
            ContextSourceMode,
            ContextSourceRequest,
            ContextVectorRequest,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_create_collection(
            name="name",
            source=ContextSourceRequest(
                mode=ContextSourceMode.EXISTING,
                schema_name="schema_name",
                table_name="table_name",
            ),
            vector=ContextVectorRequest(
                dimensions=1,
            ),
        )
        """
        _response = self._raw_client.runtime_context_create_collection(
            name=name,
            source=source,
            vector=vector,
            idempotency_key=idempotency_key,
            filter_columns=filter_columns,
            index_kind=index_kind,
            jsonb_filter_paths=jsonb_filter_paths,
            max_search_limit=max_search_limit,
            result_columns=result_columns,
            text_column=text_column,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_embedding_migrations(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EmbeddingMigrationsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingMigrationsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_embedding_migrations(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_embedding_migrations(
            collection_name, request_options=request_options
        )
        return _response.data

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
    ) -> EmbeddingMigrationsResponse:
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
        EmbeddingMigrationsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_create_embedding_migration(
            collection_name="collection_name",
            collection="collection",
            source_model_name="source_model_name",
            source_model_version="source_model_version",
            target_model_name="target_model_name",
            target_model_version="target_model_version",
            total_points=1,
        )
        """
        _response = self._raw_client.runtime_context_create_embedding_migration(
            collection_name,
            collection=collection,
            source_model_name=source_model_name,
            source_model_version=source_model_version,
            target_model_name=target_model_name,
            target_model_version=target_model_version,
            total_points=total_points,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_update_embedding_migration(
        self,
        collection_name: str,
        migration_id: int,
        *,
        processed_points: int,
        status: UpdateEmbeddingMigrationRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingMigrationsResponse:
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
        EmbeddingMigrationsResponse
            Successful Response

        Examples
        --------
        from fern.context import UpdateEmbeddingMigrationRequestStatus

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_update_embedding_migration(
            collection_name="collection_name",
            migration_id=1,
            processed_points=1,
            status=UpdateEmbeddingMigrationRequestStatus.PLANNED,
        )
        """
        _response = self._raw_client.runtime_context_update_embedding_migration(
            collection_name,
            migration_id,
            processed_points=processed_points,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_index_advisor(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IndexAdvisorResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IndexAdvisorResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_index_advisor(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_index_advisor(collection_name, request_options=request_options)
        return _response.data

    def runtime_context_index_diagnostics(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IndexDiagnosticsResponse:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IndexDiagnosticsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_index_diagnostics(
            collection_name="collection_name",
            index_name="index_name",
        )
        """
        _response = self._raw_client.runtime_context_index_diagnostics(
            collection_name, index_name, request_options=request_options
        )
        return _response.data

    def runtime_context_estimate_index_memory(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IndexMemoryEstimateResponse:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IndexMemoryEstimateResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_estimate_index_memory(
            collection_name="collection_name",
            index_name="index_name",
        )
        """
        _response = self._raw_client.runtime_context_estimate_index_memory(
            collection_name, index_name, request_options=request_options
        )
        return _response.data

    def runtime_context_index_status(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IndexStatusResponse:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IndexStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_index_status(
            collection_name="collection_name",
            index_name="index_name",
        )
        """
        _response = self._raw_client.runtime_context_index_status(
            collection_name, index_name, request_options=request_options
        )
        return _response.data

    def runtime_context_vacuum_advice(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VacuumAdviceResponse:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VacuumAdviceResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_vacuum_advice(
            collection_name="collection_name",
            index_name="index_name",
        )
        """
        _response = self._raw_client.runtime_context_vacuum_advice(
            collection_name, index_name, request_options=request_options
        )
        return _response.data

    def runtime_context_collection_info(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PgContextCollectionInfoResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PgContextCollectionInfoResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_collection_info(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_collection_info(collection_name, request_options=request_options)
        return _response.data

    def runtime_context_collection_limits(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionLimitsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionLimitsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_collection_limits(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_collection_limits(collection_name, request_options=request_options)
        return _response.data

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
    ) -> CollectionLimitsResponse:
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
        CollectionLimitsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_configure_collection_limits(
            collection_name="collection_name",
            strict_mode=True,
        )
        """
        _response = self._raw_client.runtime_context_configure_collection_limits(
            collection_name,
            strict_mode=strict_mode,
            max_candidate_budget=max_candidate_budget,
            max_dimensions=max_dimensions,
            max_filter_nodes=max_filter_nodes,
            max_index_memory_bytes=max_index_memory_bytes,
            max_points=max_points,
            max_search_limit=max_search_limit,
            max_vectors=max_vectors,
            query_timeout_ms=query_timeout_ms,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_model_versions(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelVersionsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelVersionsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_model_versions(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_model_versions(collection_name, request_options=request_options)
        return _response.data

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
    ) -> ModelVersionsResponse:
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
        ModelVersionsResponse
            Successful Response

        Examples
        --------
        from fern.context import RegisterModelVersionRequestMetric

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_register_model_version(
            collection_name="collection_name",
            collection="collection",
            dimensions=1,
            metric=RegisterModelVersionRequestMetric.L2,
            model_name="model_name",
            model_version="model_version",
        )
        """
        _response = self._raw_client.runtime_context_register_model_version(
            collection_name,
            collection=collection,
            dimensions=dimensions,
            metric=metric,
            model_name=model_name,
            model_version=model_version,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_optimization_status(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OptimizationStatusResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OptimizationStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_optimization_status(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_optimization_status(
            collection_name, request_options=request_options
        )
        return _response.data

    def runtime_context_query_cohort_stats(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueryCohortStatsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueryCohortStatsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_query_cohort_stats(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_query_cohort_stats(
            collection_name, request_options=request_options
        )
        return _response.data

    def runtime_context_query_execution_stats(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueryExecutionStatsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueryExecutionStatsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_query_execution_stats(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_query_execution_stats(
            collection_name, request_options=request_options
        )
        return _response.data

    def runtime_context_telemetry(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TelemetryResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TelemetryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_telemetry(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_telemetry(collection_name, request_options=request_options)
        return _response.data

    def runtime_context_collection_vectors(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionVectorsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionVectorsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_collection_vectors(
            collection_name="collection_name",
        )
        """
        _response = self._raw_client.runtime_context_collection_vectors(
            collection_name, request_options=request_options
        )
        return _response.data

    def runtime_context_configure_vector(
        self,
        collection_name: str,
        vector_name: str,
        *,
        hnsw_options: typing.Dict[str, typing.Any],
        quantization_options: typing.Dict[str, typing.Any],
        status: VectorConfigureRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorConfigureResponse:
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
        VectorConfigureResponse
            Successful Response

        Examples
        --------
        from fern.context import VectorConfigureRequestStatus

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_configure_vector(
            collection_name="collection_name",
            vector_name="vector_name",
            hnsw_options={"key": "value"},
            quantization_options={"key": "value"},
            status=VectorConfigureRequestStatus.READY,
        )
        """
        _response = self._raw_client.runtime_context_configure_vector(
            collection_name,
            vector_name,
            hnsw_options=hnsw_options,
            quantization_options=quantization_options,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_get_collection(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionGetResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_get_collection(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_get_collection(collection_id, request_options=request_options)
        return _response.data

    def runtime_context_delete_collection(
        self,
        collection_id: str,
        *,
        confirm_collection_id: str,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_delete_collection(
            collection_id="collection_id",
            confirm_collection_id="confirm_collection_id",
        )
        """
        _response = self._raw_client.runtime_context_delete_collection(
            collection_id,
            confirm_collection_id=confirm_collection_id,
            idempotency_key=idempotency_key,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_update_collection(
        self,
        collection_id: str,
        *,
        request: RuntimeContextUpdateCollectionRequestBody,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import CollectionSetDefaultRequest, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_update_collection(
            collection_id="collection_id",
            request=CollectionSetDefaultRequest(
                is_default=True,
            ),
        )
        """
        _response = self._raw_client.runtime_context_update_collection(
            collection_id, request=request, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def runtime_context_get_diagnostics(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DiagnosticsResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiagnosticsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_get_diagnostics(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_get_diagnostics(collection_id, request_options=request_options)
        return _response.data

    def runtime_context_list_filters(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FilterListResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FilterListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_list_filters(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_list_filters(collection_id, request_options=request_options)
        return _response.data

    def runtime_context_add_filter_column(
        self,
        collection_id: str,
        *,
        column: str,
        key: str,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_add_filter_column(
            collection_id="collection_id",
            column="column",
            key="key",
        )
        """
        _response = self._raw_client.runtime_context_add_filter_column(
            collection_id, column=column, key=key, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def runtime_context_add_filter_jsonb_path(
        self,
        collection_id: str,
        *,
        column: str,
        key: str,
        path: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_add_filter_jsonb_path(
            collection_id="collection_id",
            column="column",
            key="key",
            path=["path"],
        )
        """
        _response = self._raw_client.runtime_context_add_filter_jsonb_path(
            collection_id,
            column=column,
            key=key,
            path=path,
            idempotency_key=idempotency_key,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_scroll_points(
        self,
        collection_id: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointScrollResponse:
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
        PointScrollResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_scroll_points(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_scroll_points(
            collection_id, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    def runtime_context_delete_points(
        self,
        collection_id: str,
        *,
        source_keys: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointMutationResponse:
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
        PointMutationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_delete_points(
            collection_id="collection_id",
            source_keys=["source_keys"],
        )
        """
        _response = self._raw_client.runtime_context_delete_points(
            collection_id, source_keys=source_keys, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def runtime_context_reconcile_points(
        self,
        collection_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_reconcile_points(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_reconcile_points(
            collection_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def runtime_context_get_point_status(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PointStatusResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PointStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_get_point_status(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_get_point_status(collection_id, request_options=request_options)
        return _response.data

    def runtime_context_upsert_points(
        self,
        collection_id: str,
        *,
        source_keys: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointMutationResponse:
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
        PointMutationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_upsert_points(
            collection_id="collection_id",
            source_keys=["source_keys"],
        )
        """
        _response = self._raw_client.runtime_context_upsert_points(
            collection_id, source_keys=source_keys, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def runtime_context_reindex_collection(
        self,
        collection_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_reindex_collection(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_reindex_collection(
            collection_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def runtime_context_get_status(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionStatusResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_get_status(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_get_status(collection_id, request_options=request_options)
        return _response.data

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
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_add_vector(
            collection_id="collection_id",
            dimensions=1,
        )
        """
        _response = self._raw_client.runtime_context_add_vector(
            collection_id,
            dimensions=dimensions,
            idempotency_key=idempotency_key,
            column_name=column_name,
            index_kind=index_kind,
            metric=metric,
            mode=mode,
            name=name,
            set_default=set_default,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_verify_collection(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_verify_collection(
            collection_id="collection_id",
        )
        """
        _response = self._raw_client.runtime_context_verify_collection(collection_id, request_options=request_options)
        return _response.data

    def runtime_context_count(
        self,
        *,
        collection: str,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CountResponse:
        """
        Parameters
        ----------
        collection : str

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CountResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_count(
            collection="collection",
        )
        """
        _response = self._raw_client.runtime_context_count(
            collection=collection, filter=filter, request_options=request_options
        )
        return _response.data

    def runtime_context_discover(
        self,
        *,
        schema_names: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiscoveryResponse:
        """
        Parameters
        ----------
        schema_names : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoveryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_discover()
        """
        _response = self._raw_client.runtime_context_discover(
            schema_names=schema_names, request_options=request_options
        )
        return _response.data

    def runtime_context_explore(
        self,
        *,
        collection: str,
        context_point_ids: typing.Sequence[int],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PgContextScoredResponse:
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
        PgContextScoredResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_explore(
            collection="collection",
            context_point_ids=[1],
        )
        """
        _response = self._raw_client.runtime_context_explore(
            collection=collection, context_point_ids=context_point_ids, limit=limit, request_options=request_options
        )
        return _response.data

    def runtime_context_facets(
        self,
        *,
        collection: str,
        field: str,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FacetsResponse:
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
        FacetsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_facets(
            collection="collection",
            field="field",
        )
        """
        _response = self._raw_client.runtime_context_facets(
            collection=collection, field=field, filter=filter, limit=limit, request_options=request_options
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_grouped_search(
            collection="collection",
            group_by="group_by",
        )
        """
        _response = self._raw_client.runtime_context_grouped_search(
            collection=collection,
            group_by=group_by,
            idempotency_key=idempotency_key,
            embedding=embedding,
            group_limit=group_limit,
            limit=limit,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, GraphStart

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_graph_first(
            collection="collection",
            start=GraphStart(
                id="id",
                schema="schema",
                table="table",
            ),
        )
        """
        _response = self._raw_client.runtime_context_graph_first(
            collection=collection,
            start=start,
            idempotency_key=idempotency_key,
            direction=direction,
            embedding=embedding,
            filter=filter,
            graph_limit=graph_limit,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ContextJointResponse:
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
        ContextJointResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_joint(
            collection="collection",
        )
        """
        _response = self._raw_client.runtime_context_joint(
            collection=collection,
            idempotency_key=idempotency_key,
            context_limit=context_limit,
            direction=direction,
            embedding=embedding,
            filter=filter,
            graph_limit=graph_limit,
            limit=limit,
            max_depth=max_depth,
            query=query,
            relationship_types=relationship_types,
            seed_limit=seed_limit,
            starts=starts,
            text=text,
            traversal_limit=traversal_limit,
            use_credits=use_credits,
            vector_name=vector_name,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, GraphStart

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_rank_fusion(
            collection="collection",
            start=GraphStart(
                id="id",
                schema="schema",
                table="table",
            ),
        )
        """
        _response = self._raw_client.runtime_context_rank_fusion(
            collection=collection,
            start=start,
            idempotency_key=idempotency_key,
            context_limit=context_limit,
            direction=direction,
            embedding=embedding,
            filter=filter,
            graph_limit=graph_limit,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_text_hybrid(
            collection="collection",
            query="query",
        )
        """
        _response = self._raw_client.runtime_context_text_hybrid(
            collection=collection,
            query=query,
            idempotency_key=idempotency_key,
            embedding=embedding,
            limit=limit,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_vector_first(
            collection="collection",
        )
        """
        _response = self._raw_client.runtime_context_vector_first(
            collection=collection,
            idempotency_key=idempotency_key,
            context_limit=context_limit,
            direction=direction,
            embedding=embedding,
            filter=filter,
            graph_limit=graph_limit,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_get_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_get_onboarding()
        """
        _response = self._raw_client.runtime_context_get_onboarding(request_options=request_options)
        return _response.data

    def runtime_context_acknowledge_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_acknowledge_onboarding()
        """
        _response = self._raw_client.runtime_context_acknowledge_onboarding(request_options=request_options)
        return _response.data

    def runtime_context_dismiss_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_dismiss_onboarding()
        """
        _response = self._raw_client.runtime_context_dismiss_onboarding(request_options=request_options)
        return _response.data

    def runtime_context_evaluate_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_evaluate_onboarding()
        """
        _response = self._raw_client.runtime_context_evaluate_onboarding(request_options=request_options)
        return _response.data

    def runtime_context_refresh_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_refresh_onboarding()
        """
        _response = self._raw_client.runtime_context_refresh_onboarding(request_options=request_options)
        return _response.data

    def runtime_context_list_operations(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        collection_id: typing.Optional[str] = None,
        kind: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationListResponse:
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
        OperationListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_list_operations()
        """
        _response = self._raw_client.runtime_context_list_operations(
            limit=limit,
            cursor=cursor,
            collection_id=collection_id,
            kind=kind,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_get_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        operation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_get_operation(
            operation_id="operation_id",
        )
        """
        _response = self._raw_client.runtime_context_get_operation(operation_id, request_options=request_options)
        return _response.data

    def runtime_context_cancel_operation(
        self,
        operation_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        operation_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_cancel_operation(
            operation_id="operation_id",
        )
        """
        _response = self._raw_client.runtime_context_cancel_operation(
            operation_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def runtime_context_retry_operation(
        self,
        operation_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        operation_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_retry_operation(
            operation_id="operation_id",
        )
        """
        _response = self._raw_client.runtime_context_retry_operation(
            operation_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def runtime_context_backfill_points(
        self,
        *,
        collection: str,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointBatchResponse:
        """
        Parameters
        ----------
        collection : str

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PointBatchResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_backfill_points(
            collection="collection",
        )
        """
        _response = self._raw_client.runtime_context_backfill_points(
            collection=collection, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    def runtime_context_bulk_delete_points(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointBatchResponse:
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
        PointBatchResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_bulk_delete_points(
            collection="collection",
            source_keys=["source_keys"],
        )
        """
        _response = self._raw_client.runtime_context_bulk_delete_points(
            collection=collection, source_keys=source_keys, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    def runtime_context_bulk_upsert_points(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointBatchResponse:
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
        PointBatchResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_bulk_upsert_points(
            collection="collection",
            source_keys=["source_keys"],
        )
        """
        _response = self._raw_client.runtime_context_bulk_upsert_points(
            collection=collection, source_keys=source_keys, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    def runtime_context_set_payload(
        self,
        *,
        collection: str,
        payload: typing.Dict[str, typing.Any],
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayloadMutationResponse:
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
        PayloadMutationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_set_payload(
            collection="collection",
            payload={"key": "value"},
            source_keys=["source_keys"],
        )
        """
        _response = self._raw_client.runtime_context_set_payload(
            collection=collection, payload=payload, source_keys=source_keys, request_options=request_options
        )
        return _response.data

    def runtime_context_clear_payload(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayloadMutationResponse:
        """
        Parameters
        ----------
        collection : str

        source_keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayloadMutationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_clear_payload(
            collection="collection",
            source_keys=["source_keys"],
        )
        """
        _response = self._raw_client.runtime_context_clear_payload(
            collection=collection, source_keys=source_keys, request_options=request_options
        )
        return _response.data

    def runtime_context_delete_payload(
        self,
        *,
        collection: str,
        payload_keys: typing.Sequence[str],
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayloadMutationResponse:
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
        PayloadMutationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_delete_payload(
            collection="collection",
            payload_keys=["payload_keys"],
            source_keys=["source_keys"],
        )
        """
        _response = self._raw_client.runtime_context_delete_payload(
            collection=collection, payload_keys=payload_keys, source_keys=source_keys, request_options=request_options
        )
        return _response.data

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
    ) -> PreflightResponse:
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
        PreflightResponse
            Successful Response

        Examples
        --------
        from fern import (
            ContextSourceMode,
            ContextSourceRequest,
            ContextVectorRequest,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_preflight(
            name="name",
            source=ContextSourceRequest(
                mode=ContextSourceMode.EXISTING,
                schema_name="schema_name",
                table_name="table_name",
            ),
            vector=ContextVectorRequest(
                dimensions=1,
            ),
        )
        """
        _response = self._raw_client.runtime_context_preflight(
            name=name,
            source=source,
            vector=vector,
            filter_columns=filter_columns,
            index_kind=index_kind,
            jsonb_filter_paths=jsonb_filter_paths,
            max_search_limit=max_search_limit,
            result_columns=result_columns,
            text_column=text_column,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_execute_query(
        self,
        *,
        collection: str,
        plan: ContextQueryPlan,
        idempotency_key: typing.Optional[str] = None,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> QueryExecutionResponse:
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
        QueryExecutionResponse
            Successful Response

        Examples
        --------
        from fern import ContextQueryPlan, ContextQueryPlanKind, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_execute_query(
            collection="collection",
            plan=ContextQueryPlan(
                kind=ContextQueryPlanKind.NEAREST,
            ),
        )
        """
        _response = self._raw_client.runtime_context_execute_query(
            collection=collection,
            plan=plan,
            idempotency_key=idempotency_key,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_explain_query(
        self, *, collection: str, text_column: str, request_options: typing.Optional[RequestOptions] = None
    ) -> QueryExplainResponse:
        """
        Parameters
        ----------
        collection : str

        text_column : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueryExplainResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_explain_query(
            collection="collection",
            text_column="text_column",
        )
        """
        _response = self._raw_client.runtime_context_explain_query(
            collection=collection, text_column=text_column, request_options=request_options
        )
        return _response.data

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
    ) -> RecallCheckResponse:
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
        RecallCheckResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_recall_check(
            collection="collection",
            embedding=[1.1],
        )
        """
        _response = self._raw_client.runtime_context_recall_check(
            collection=collection,
            embedding=embedding,
            filter=filter,
            limit=limit,
            minimum_recall=minimum_recall,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> PgContextScoredResponse:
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
        PgContextScoredResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_recommend(
            collection="collection",
        )
        """
        _response = self._raw_client.runtime_context_recommend(
            collection=collection,
            limit=limit,
            negative_point_ids=negative_point_ids,
            negative_vectors=negative_vectors,
            positive_point_ids=positive_point_ids,
            positive_vectors=positive_vectors,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_search(
            collection="collection",
        )
        """
        _response = self._raw_client.runtime_context_search(
            collection=collection,
            idempotency_key=idempotency_key,
            embedding=embedding,
            filter=filter,
            limit=limit,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> PgContextScoredResponse:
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
        PgContextScoredResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_candidate_search(
            candidate_point_ids=[1],
            collection="collection",
        )
        """
        _response = self._raw_client.runtime_context_candidate_search(
            candidate_point_ids=candidate_point_ids,
            collection=collection,
            idempotency_key=idempotency_key,
            embedding=embedding,
            filter=filter,
            limit=limit,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

    def runtime_context_discover_points(
        self,
        *,
        collection: str,
        context_point_ids: typing.Sequence[int],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PgContextScoredResponse:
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
        PgContextScoredResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_discover_points(
            collection="collection",
            context_point_ids=[1],
        )
        """
        _response = self._raw_client.runtime_context_discover_points(
            collection=collection, context_point_ids=context_point_ids, limit=limit, request_options=request_options
        )
        return _response.data

    def runtime_context_raw_vector_search(
        self,
        *,
        metric: RawVectorSearchRequestMetric,
        point_ids: typing.Sequence[int],
        query: typing.Sequence[float],
        vectors: typing.Sequence[typing.Sequence[float]],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RawVectorSearchResponse:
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
        RawVectorSearchResponse
            Successful Response

        Examples
        --------
        from fern.context import RawVectorSearchRequestMetric

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.context.runtime_context_raw_vector_search(
            metric=RawVectorSearchRequestMetric.L2,
            point_ids=[1],
            query=[1.1],
            vectors=[[1.1]],
        )
        """
        _response = self._raw_client.runtime_context_raw_vector_search(
            metric=metric,
            point_ids=point_ids,
            query=query,
            vectors=vectors,
            limit=limit,
            request_options=request_options,
        )
        return _response.data


class AsyncContextClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContextClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContextClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContextClient
        """
        return self._raw_client

    async def runtime_context_list_collection_aliases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionAliasListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionAliasListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_list_collection_aliases()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_list_collection_aliases(request_options=request_options)
        return _response.data

    async def runtime_context_create_collection_alias(
        self, *, alias_name: str, target_collection_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionAliasResponse:
        """
        Parameters
        ----------
        alias_name : str

        target_collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionAliasResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_create_collection_alias(
                alias_name="alias_name",
                target_collection_name="target_collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_create_collection_alias(
            alias_name=alias_name, target_collection_name=target_collection_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_drop_collection_alias(
        self, alias_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionAliasDropResponse:
        """
        Parameters
        ----------
        alias_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionAliasDropResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_drop_collection_alias(
                alias_name="alias_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_drop_collection_alias(
            alias_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CapabilitiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilitiesResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_capabilities(request_options=request_options)
        return _response.data

    async def runtime_context_list_collections(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CollectionListResponse:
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
        CollectionListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_list_collections()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_list_collections(
            limit=limit, cursor=cursor, status=status, request_options=request_options
        )
        return _response.data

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
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ContextSourceMode,
            ContextSourceRequest,
            ContextVectorRequest,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_create_collection(
                name="name",
                source=ContextSourceRequest(
                    mode=ContextSourceMode.EXISTING,
                    schema_name="schema_name",
                    table_name="table_name",
                ),
                vector=ContextVectorRequest(
                    dimensions=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_create_collection(
            name=name,
            source=source,
            vector=vector,
            idempotency_key=idempotency_key,
            filter_columns=filter_columns,
            index_kind=index_kind,
            jsonb_filter_paths=jsonb_filter_paths,
            max_search_limit=max_search_limit,
            result_columns=result_columns,
            text_column=text_column,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_embedding_migrations(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EmbeddingMigrationsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingMigrationsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_embedding_migrations(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_embedding_migrations(
            collection_name, request_options=request_options
        )
        return _response.data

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
    ) -> EmbeddingMigrationsResponse:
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
        EmbeddingMigrationsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_create_embedding_migration(
                collection_name="collection_name",
                collection="collection",
                source_model_name="source_model_name",
                source_model_version="source_model_version",
                target_model_name="target_model_name",
                target_model_version="target_model_version",
                total_points=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_create_embedding_migration(
            collection_name,
            collection=collection,
            source_model_name=source_model_name,
            source_model_version=source_model_version,
            target_model_name=target_model_name,
            target_model_version=target_model_version,
            total_points=total_points,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_update_embedding_migration(
        self,
        collection_name: str,
        migration_id: int,
        *,
        processed_points: int,
        status: UpdateEmbeddingMigrationRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingMigrationsResponse:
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
        EmbeddingMigrationsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.context import UpdateEmbeddingMigrationRequestStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_update_embedding_migration(
                collection_name="collection_name",
                migration_id=1,
                processed_points=1,
                status=UpdateEmbeddingMigrationRequestStatus.PLANNED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_update_embedding_migration(
            collection_name,
            migration_id,
            processed_points=processed_points,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_index_advisor(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IndexAdvisorResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IndexAdvisorResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_index_advisor(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_index_advisor(
            collection_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_index_diagnostics(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IndexDiagnosticsResponse:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IndexDiagnosticsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_index_diagnostics(
                collection_name="collection_name",
                index_name="index_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_index_diagnostics(
            collection_name, index_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_estimate_index_memory(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IndexMemoryEstimateResponse:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IndexMemoryEstimateResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_estimate_index_memory(
                collection_name="collection_name",
                index_name="index_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_estimate_index_memory(
            collection_name, index_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_index_status(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IndexStatusResponse:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IndexStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_index_status(
                collection_name="collection_name",
                index_name="index_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_index_status(
            collection_name, index_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_vacuum_advice(
        self, collection_name: str, index_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VacuumAdviceResponse:
        """
        Parameters
        ----------
        collection_name : str

        index_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VacuumAdviceResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_vacuum_advice(
                collection_name="collection_name",
                index_name="index_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_vacuum_advice(
            collection_name, index_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_collection_info(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PgContextCollectionInfoResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PgContextCollectionInfoResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_collection_info(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_collection_info(
            collection_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_collection_limits(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionLimitsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionLimitsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_collection_limits(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_collection_limits(
            collection_name, request_options=request_options
        )
        return _response.data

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
    ) -> CollectionLimitsResponse:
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
        CollectionLimitsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_configure_collection_limits(
                collection_name="collection_name",
                strict_mode=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_configure_collection_limits(
            collection_name,
            strict_mode=strict_mode,
            max_candidate_budget=max_candidate_budget,
            max_dimensions=max_dimensions,
            max_filter_nodes=max_filter_nodes,
            max_index_memory_bytes=max_index_memory_bytes,
            max_points=max_points,
            max_search_limit=max_search_limit,
            max_vectors=max_vectors,
            query_timeout_ms=query_timeout_ms,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_model_versions(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelVersionsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelVersionsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_model_versions(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_model_versions(
            collection_name, request_options=request_options
        )
        return _response.data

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
    ) -> ModelVersionsResponse:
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
        ModelVersionsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.context import RegisterModelVersionRequestMetric

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_register_model_version(
                collection_name="collection_name",
                collection="collection",
                dimensions=1,
                metric=RegisterModelVersionRequestMetric.L2,
                model_name="model_name",
                model_version="model_version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_register_model_version(
            collection_name,
            collection=collection,
            dimensions=dimensions,
            metric=metric,
            model_name=model_name,
            model_version=model_version,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_optimization_status(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OptimizationStatusResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OptimizationStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_optimization_status(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_optimization_status(
            collection_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_query_cohort_stats(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueryCohortStatsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueryCohortStatsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_query_cohort_stats(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_query_cohort_stats(
            collection_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_query_execution_stats(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueryExecutionStatsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueryExecutionStatsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_query_execution_stats(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_query_execution_stats(
            collection_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_telemetry(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TelemetryResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TelemetryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_telemetry(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_telemetry(collection_name, request_options=request_options)
        return _response.data

    async def runtime_context_collection_vectors(
        self, collection_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionVectorsResponse:
        """
        Parameters
        ----------
        collection_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionVectorsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_collection_vectors(
                collection_name="collection_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_collection_vectors(
            collection_name, request_options=request_options
        )
        return _response.data

    async def runtime_context_configure_vector(
        self,
        collection_name: str,
        vector_name: str,
        *,
        hnsw_options: typing.Dict[str, typing.Any],
        quantization_options: typing.Dict[str, typing.Any],
        status: VectorConfigureRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VectorConfigureResponse:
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
        VectorConfigureResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.context import VectorConfigureRequestStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_configure_vector(
                collection_name="collection_name",
                vector_name="vector_name",
                hnsw_options={"key": "value"},
                quantization_options={"key": "value"},
                status=VectorConfigureRequestStatus.READY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_configure_vector(
            collection_name,
            vector_name,
            hnsw_options=hnsw_options,
            quantization_options=quantization_options,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_get_collection(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionGetResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_get_collection(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_get_collection(
            collection_id, request_options=request_options
        )
        return _response.data

    async def runtime_context_delete_collection(
        self,
        collection_id: str,
        *,
        confirm_collection_id: str,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_delete_collection(
                collection_id="collection_id",
                confirm_collection_id="confirm_collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_delete_collection(
            collection_id,
            confirm_collection_id=confirm_collection_id,
            idempotency_key=idempotency_key,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_update_collection(
        self,
        collection_id: str,
        *,
        request: RuntimeContextUpdateCollectionRequestBody,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CollectionSetDefaultRequest

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_update_collection(
                collection_id="collection_id",
                request=CollectionSetDefaultRequest(
                    is_default=True,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_update_collection(
            collection_id, request=request, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def runtime_context_get_diagnostics(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DiagnosticsResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiagnosticsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_get_diagnostics(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_get_diagnostics(
            collection_id, request_options=request_options
        )
        return _response.data

    async def runtime_context_list_filters(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FilterListResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FilterListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_list_filters(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_list_filters(collection_id, request_options=request_options)
        return _response.data

    async def runtime_context_add_filter_column(
        self,
        collection_id: str,
        *,
        column: str,
        key: str,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_add_filter_column(
                collection_id="collection_id",
                column="column",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_add_filter_column(
            collection_id, column=column, key=key, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def runtime_context_add_filter_jsonb_path(
        self,
        collection_id: str,
        *,
        column: str,
        key: str,
        path: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_add_filter_jsonb_path(
                collection_id="collection_id",
                column="column",
                key="key",
                path=["path"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_add_filter_jsonb_path(
            collection_id,
            column=column,
            key=key,
            path=path,
            idempotency_key=idempotency_key,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_scroll_points(
        self,
        collection_id: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointScrollResponse:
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
        PointScrollResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_scroll_points(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_scroll_points(
            collection_id, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def runtime_context_delete_points(
        self,
        collection_id: str,
        *,
        source_keys: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointMutationResponse:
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
        PointMutationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_delete_points(
                collection_id="collection_id",
                source_keys=["source_keys"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_delete_points(
            collection_id, source_keys=source_keys, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def runtime_context_reconcile_points(
        self,
        collection_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_reconcile_points(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_reconcile_points(
            collection_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def runtime_context_get_point_status(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PointStatusResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PointStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_get_point_status(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_get_point_status(
            collection_id, request_options=request_options
        )
        return _response.data

    async def runtime_context_upsert_points(
        self,
        collection_id: str,
        *,
        source_keys: typing.Sequence[str],
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointMutationResponse:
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
        PointMutationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_upsert_points(
                collection_id="collection_id",
                source_keys=["source_keys"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_upsert_points(
            collection_id, source_keys=source_keys, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def runtime_context_reindex_collection(
        self,
        collection_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        collection_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_reindex_collection(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_reindex_collection(
            collection_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def runtime_context_get_status(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CollectionStatusResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CollectionStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_get_status(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_get_status(collection_id, request_options=request_options)
        return _response.data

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
    ) -> OperationEnvelope:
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
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_add_vector(
                collection_id="collection_id",
                dimensions=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_add_vector(
            collection_id,
            dimensions=dimensions,
            idempotency_key=idempotency_key,
            column_name=column_name,
            index_kind=index_kind,
            metric=metric,
            mode=mode,
            name=name,
            set_default=set_default,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_verify_collection(
        self, collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationResponse:
        """
        Parameters
        ----------
        collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_verify_collection(
                collection_id="collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_verify_collection(
            collection_id, request_options=request_options
        )
        return _response.data

    async def runtime_context_count(
        self,
        *,
        collection: str,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CountResponse:
        """
        Parameters
        ----------
        collection : str

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CountResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_count(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_count(
            collection=collection, filter=filter, request_options=request_options
        )
        return _response.data

    async def runtime_context_discover(
        self,
        *,
        schema_names: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiscoveryResponse:
        """
        Parameters
        ----------
        schema_names : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoveryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_discover()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_discover(
            schema_names=schema_names, request_options=request_options
        )
        return _response.data

    async def runtime_context_explore(
        self,
        *,
        collection: str,
        context_point_ids: typing.Sequence[int],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PgContextScoredResponse:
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
        PgContextScoredResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_explore(
                collection="collection",
                context_point_ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_explore(
            collection=collection, context_point_ids=context_point_ids, limit=limit, request_options=request_options
        )
        return _response.data

    async def runtime_context_facets(
        self,
        *,
        collection: str,
        field: str,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FacetsResponse:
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
        FacetsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_facets(
                collection="collection",
                field="field",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_facets(
            collection=collection, field=field, filter=filter, limit=limit, request_options=request_options
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_grouped_search(
                collection="collection",
                group_by="group_by",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_grouped_search(
            collection=collection,
            group_by=group_by,
            idempotency_key=idempotency_key,
            embedding=embedding,
            group_limit=group_limit,
            limit=limit,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GraphStart

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_graph_first(
                collection="collection",
                start=GraphStart(
                    id="id",
                    schema="schema",
                    table="table",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_graph_first(
            collection=collection,
            start=start,
            idempotency_key=idempotency_key,
            direction=direction,
            embedding=embedding,
            filter=filter,
            graph_limit=graph_limit,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ContextJointResponse:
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
        ContextJointResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_joint(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_joint(
            collection=collection,
            idempotency_key=idempotency_key,
            context_limit=context_limit,
            direction=direction,
            embedding=embedding,
            filter=filter,
            graph_limit=graph_limit,
            limit=limit,
            max_depth=max_depth,
            query=query,
            relationship_types=relationship_types,
            seed_limit=seed_limit,
            starts=starts,
            text=text,
            traversal_limit=traversal_limit,
            use_credits=use_credits,
            vector_name=vector_name,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GraphStart

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_rank_fusion(
                collection="collection",
                start=GraphStart(
                    id="id",
                    schema="schema",
                    table="table",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_rank_fusion(
            collection=collection,
            start=start,
            idempotency_key=idempotency_key,
            context_limit=context_limit,
            direction=direction,
            embedding=embedding,
            filter=filter,
            graph_limit=graph_limit,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_text_hybrid(
                collection="collection",
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_text_hybrid(
            collection=collection,
            query=query,
            idempotency_key=idempotency_key,
            embedding=embedding,
            limit=limit,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_vector_first(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_vector_first(
            collection=collection,
            idempotency_key=idempotency_key,
            context_limit=context_limit,
            direction=direction,
            embedding=embedding,
            filter=filter,
            graph_limit=graph_limit,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_get_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_get_onboarding()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_get_onboarding(request_options=request_options)
        return _response.data

    async def runtime_context_acknowledge_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_acknowledge_onboarding()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_acknowledge_onboarding(request_options=request_options)
        return _response.data

    async def runtime_context_dismiss_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_dismiss_onboarding()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_dismiss_onboarding(request_options=request_options)
        return _response.data

    async def runtime_context_evaluate_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_evaluate_onboarding()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_evaluate_onboarding(request_options=request_options)
        return _response.data

    async def runtime_context_refresh_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContextOnboardingResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContextOnboardingResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_refresh_onboarding()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_refresh_onboarding(request_options=request_options)
        return _response.data

    async def runtime_context_list_operations(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        collection_id: typing.Optional[str] = None,
        kind: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationListResponse:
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
        OperationListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_list_operations()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_list_operations(
            limit=limit,
            cursor=cursor,
            collection_id=collection_id,
            kind=kind,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_get_operation(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        operation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_get_operation(
                operation_id="operation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_get_operation(operation_id, request_options=request_options)
        return _response.data

    async def runtime_context_cancel_operation(
        self,
        operation_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        operation_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_cancel_operation(
                operation_id="operation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_cancel_operation(
            operation_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def runtime_context_retry_operation(
        self,
        operation_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OperationEnvelope:
        """
        Parameters
        ----------
        operation_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationEnvelope
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_retry_operation(
                operation_id="operation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_retry_operation(
            operation_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def runtime_context_backfill_points(
        self,
        *,
        collection: str,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointBatchResponse:
        """
        Parameters
        ----------
        collection : str

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PointBatchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_backfill_points(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_backfill_points(
            collection=collection, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    async def runtime_context_bulk_delete_points(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointBatchResponse:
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
        PointBatchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_bulk_delete_points(
                collection="collection",
                source_keys=["source_keys"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_bulk_delete_points(
            collection=collection, source_keys=source_keys, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    async def runtime_context_bulk_upsert_points(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PointBatchResponse:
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
        PointBatchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_bulk_upsert_points(
                collection="collection",
                source_keys=["source_keys"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_bulk_upsert_points(
            collection=collection, source_keys=source_keys, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    async def runtime_context_set_payload(
        self,
        *,
        collection: str,
        payload: typing.Dict[str, typing.Any],
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayloadMutationResponse:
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
        PayloadMutationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_set_payload(
                collection="collection",
                payload={"key": "value"},
                source_keys=["source_keys"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_set_payload(
            collection=collection, payload=payload, source_keys=source_keys, request_options=request_options
        )
        return _response.data

    async def runtime_context_clear_payload(
        self,
        *,
        collection: str,
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayloadMutationResponse:
        """
        Parameters
        ----------
        collection : str

        source_keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayloadMutationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_clear_payload(
                collection="collection",
                source_keys=["source_keys"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_clear_payload(
            collection=collection, source_keys=source_keys, request_options=request_options
        )
        return _response.data

    async def runtime_context_delete_payload(
        self,
        *,
        collection: str,
        payload_keys: typing.Sequence[str],
        source_keys: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayloadMutationResponse:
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
        PayloadMutationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_delete_payload(
                collection="collection",
                payload_keys=["payload_keys"],
                source_keys=["source_keys"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_delete_payload(
            collection=collection, payload_keys=payload_keys, source_keys=source_keys, request_options=request_options
        )
        return _response.data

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
    ) -> PreflightResponse:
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
        PreflightResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ContextSourceMode,
            ContextSourceRequest,
            ContextVectorRequest,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_preflight(
                name="name",
                source=ContextSourceRequest(
                    mode=ContextSourceMode.EXISTING,
                    schema_name="schema_name",
                    table_name="table_name",
                ),
                vector=ContextVectorRequest(
                    dimensions=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_preflight(
            name=name,
            source=source,
            vector=vector,
            filter_columns=filter_columns,
            index_kind=index_kind,
            jsonb_filter_paths=jsonb_filter_paths,
            max_search_limit=max_search_limit,
            result_columns=result_columns,
            text_column=text_column,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_execute_query(
        self,
        *,
        collection: str,
        plan: ContextQueryPlan,
        idempotency_key: typing.Optional[str] = None,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> QueryExecutionResponse:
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
        QueryExecutionResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ContextQueryPlan, ContextQueryPlanKind

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_execute_query(
                collection="collection",
                plan=ContextQueryPlan(
                    kind=ContextQueryPlanKind.NEAREST,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_execute_query(
            collection=collection,
            plan=plan,
            idempotency_key=idempotency_key,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_explain_query(
        self, *, collection: str, text_column: str, request_options: typing.Optional[RequestOptions] = None
    ) -> QueryExplainResponse:
        """
        Parameters
        ----------
        collection : str

        text_column : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueryExplainResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_explain_query(
                collection="collection",
                text_column="text_column",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_explain_query(
            collection=collection, text_column=text_column, request_options=request_options
        )
        return _response.data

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
    ) -> RecallCheckResponse:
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
        RecallCheckResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_recall_check(
                collection="collection",
                embedding=[1.1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_recall_check(
            collection=collection,
            embedding=embedding,
            filter=filter,
            limit=limit,
            minimum_recall=minimum_recall,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> PgContextScoredResponse:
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
        PgContextScoredResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_recommend(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_recommend(
            collection=collection,
            limit=limit,
            negative_point_ids=negative_point_ids,
            negative_vectors=negative_vectors,
            positive_point_ids=positive_point_ids,
            positive_vectors=positive_vectors,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RankedResponse:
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
        RankedResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_search(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_search(
            collection=collection,
            idempotency_key=idempotency_key,
            embedding=embedding,
            filter=filter,
            limit=limit,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> PgContextScoredResponse:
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
        PgContextScoredResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_candidate_search(
                candidate_point_ids=[1],
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_candidate_search(
            candidate_point_ids=candidate_point_ids,
            collection=collection,
            idempotency_key=idempotency_key,
            embedding=embedding,
            filter=filter,
            limit=limit,
            text=text,
            use_credits=use_credits,
            vector_name=vector_name,
            request_options=request_options,
        )
        return _response.data

    async def runtime_context_discover_points(
        self,
        *,
        collection: str,
        context_point_ids: typing.Sequence[int],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PgContextScoredResponse:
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
        PgContextScoredResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_discover_points(
                collection="collection",
                context_point_ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_discover_points(
            collection=collection, context_point_ids=context_point_ids, limit=limit, request_options=request_options
        )
        return _response.data

    async def runtime_context_raw_vector_search(
        self,
        *,
        metric: RawVectorSearchRequestMetric,
        point_ids: typing.Sequence[int],
        query: typing.Sequence[float],
        vectors: typing.Sequence[typing.Sequence[float]],
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RawVectorSearchResponse:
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
        RawVectorSearchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.context import RawVectorSearchRequestMetric

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.context.runtime_context_raw_vector_search(
                metric=RawVectorSearchRequestMetric.L2,
                point_ids=[1],
                query=[1.1],
                vectors=[[1.1]],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_context_raw_vector_search(
            metric=metric,
            point_ids=point_ids,
            query=query,
            vectors=vectors,
            limit=limit,
            request_options=request_options,
        )
        return _response.data
