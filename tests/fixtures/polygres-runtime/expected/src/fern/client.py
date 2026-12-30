

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.change_text_operation_v1text_operations_operation_id_action_post_request_action import (
    ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction,
)
from .types.entity_ref import EntityRef
from .types.graph_connection_request_direction import GraphConnectionRequestDirection
from .types.graph_expand_request_direction import GraphExpandRequestDirection
from .types.graph_filter_column_request import GraphFilterColumnRequest
from .types.graph_path_request_direction import GraphPathRequestDirection
from .types.graph_registered_relationship_request import GraphRegisteredRelationshipRequest
from .types.graph_registered_table_request import GraphRegisteredTableRequest
from .types.graph_system_settings_request_graph_oom_action import GraphSystemSettingsRequestGraphOomAction
from .types.graph_table_ref import GraphTableRef
from .types.hybrid_request_direction import HybridRequestDirection
from .types.text_configuration_create_request_search_kind import TextConfigurationCreateRequestSearchKind
from .types.text_configuration_create_request_tsvector import TextConfigurationCreateRequestTsvector
from .types.vector_configuration_create_request_index_kind import VectorConfigurationCreateRequestIndexKind
from .types.vector_configuration_create_request_metric import VectorConfigurationCreateRequestMetric
from .types.vector_configuration_patch_request_metric import VectorConfigurationPatchRequestMetric

if typing.TYPE_CHECKING:
    from .context.client import AsyncContextClient, ContextClient
    from .embeddings.client import AsyncEmbeddingsClient, EmbeddingsClient
    from .rows.client import AsyncRowsClient, RowsClient

OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    polygres_api_version : typing.Optional[str]
    Examples
    --------
    from fern import FernApi

    client = FernApi(
        token="YOUR_TOKEN",
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
        polygres_api_version: typing.Optional[str] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=base_url,
            token=token,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
            polygres_api_version=polygres_api_version,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._context: typing.Optional[ContextClient] = None
        self._embeddings: typing.Optional[EmbeddingsClient] = None
        self._rows: typing.Optional[RowsClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def runtime_connection_info_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_connection_info_get()
        """
        _response = self._raw_client.runtime_connection_info_get(request_options=request_options)
        return _response.data

    def build_graph_v1graph_build_post(
        self, *, concurrent: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        concurrent : typing.Optional[bool]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.build_graph_v1graph_build_post()
        """
        _response = self._raw_client.build_graph_v1graph_build_post(
            concurrent=concurrent, request_options=request_options
        )
        return _response.data

    def get_graph_configuration_v1graph_configuration_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_graph_configuration_v1graph_configuration_get()
        """
        _response = self._raw_client.get_graph_configuration_v1graph_configuration_get(request_options=request_options)
        return _response.data

    def put_graph_configuration_v1graph_configuration_put(
        self,
        *,
        filter_columns: typing.Optional[typing.Sequence[GraphFilterColumnRequest]] = OMIT,
        registered_relationships: typing.Optional[typing.Sequence[GraphRegisteredRelationshipRequest]] = OMIT,
        registered_tables: typing.Optional[typing.Sequence[GraphRegisteredTableRequest]] = OMIT,
        runtime_settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        filter_columns : typing.Optional[typing.Sequence[GraphFilterColumnRequest]]

        registered_relationships : typing.Optional[typing.Sequence[GraphRegisteredRelationshipRequest]]

        registered_tables : typing.Optional[typing.Sequence[GraphRegisteredTableRequest]]

        runtime_settings : typing.Optional[typing.Dict[str, typing.Any]]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.put_graph_configuration_v1graph_configuration_put()
        """
        _response = self._raw_client.put_graph_configuration_v1graph_configuration_put(
            filter_columns=filter_columns,
            registered_relationships=registered_relationships,
            registered_tables=registered_tables,
            runtime_settings=runtime_settings,
            request_options=request_options,
        )
        return _response.data

    def runtime_graph_connection(
        self,
        *,
        entities: typing.Sequence[EntityRef],
        direction: typing.Optional[GraphConnectionRequestDirection] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        entities : typing.Sequence[EntityRef]

        direction : typing.Optional[GraphConnectionRequestDirection]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import EntityRef, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_graph_connection(
            entities=[
                EntityRef(
                    id="id",
                    schema="schema",
                    table="table",
                )
            ],
        )
        """
        _response = self._raw_client.runtime_graph_connection(
            entities=entities,
            direction=direction,
            max_depth=max_depth,
            relationship_types=relationship_types,
            request_options=request_options,
        )
        return _response.data

    def discover_graph_v1graph_discover_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.discover_graph_v1graph_discover_post()
        """
        _response = self._raw_client.discover_graph_v1graph_discover_post(request_options=request_options)
        return _response.data

    def runtime_graph_expand(
        self,
        *,
        start: EntityRef,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[GraphExpandRequestDirection] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        target_table: typing.Optional[GraphTableRef] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        start : EntityRef

        cursor : typing.Optional[str]

        direction : typing.Optional[GraphExpandRequestDirection]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        target_table : typing.Optional[GraphTableRef]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import EntityRef, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_graph_expand(
            start=EntityRef(
                id="id",
                schema="schema",
                table="table",
            ),
        )
        """
        _response = self._raw_client.runtime_graph_expand(
            start=start,
            cursor=cursor,
            direction=direction,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            target_table=target_table,
            request_options=request_options,
        )
        return _response.data

    def graph_maintenance_v1graph_maintenance_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.graph_maintenance_v1graph_maintenance_post()
        """
        _response = self._raw_client.graph_maintenance_v1graph_maintenance_post(request_options=request_options)
        return _response.data

    def runtime_graph_neighborhood(
        self,
        *,
        start: EntityRef,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[GraphExpandRequestDirection] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        target_table: typing.Optional[GraphTableRef] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        start : EntityRef

        cursor : typing.Optional[str]

        direction : typing.Optional[GraphExpandRequestDirection]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        target_table : typing.Optional[GraphTableRef]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import EntityRef, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_graph_neighborhood(
            start=EntityRef(
                id="id",
                schema="schema",
                table="table",
            ),
        )
        """
        _response = self._raw_client.runtime_graph_neighborhood(
            start=start,
            cursor=cursor,
            direction=direction,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            target_table=target_table,
            request_options=request_options,
        )
        return _response.data

    def runtime_graph_path(
        self,
        *,
        source: EntityRef,
        target: EntityRef,
        direction: typing.Optional[GraphPathRequestDirection] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        source : EntityRef

        target : EntityRef

        direction : typing.Optional[GraphPathRequestDirection]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import EntityRef, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_graph_path(
            source=EntityRef(
                id="id",
                schema="schema",
                table="table",
            ),
            target=EntityRef(
                id="id",
                schema="schema",
                table="table",
            ),
        )
        """
        _response = self._raw_client.runtime_graph_path(
            source=source,
            target=target,
            direction=direction,
            max_depth=max_depth,
            relationship_types=relationship_types,
            request_options=request_options,
        )
        return _response.data

    def runtime_graph_related(
        self,
        *,
        start: EntityRef,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[GraphExpandRequestDirection] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        target_table: typing.Optional[GraphTableRef] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        start : EntityRef

        cursor : typing.Optional[str]

        direction : typing.Optional[GraphExpandRequestDirection]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        target_table : typing.Optional[GraphTableRef]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import EntityRef, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_graph_related(
            start=EntityRef(
                id="id",
                schema="schema",
                table="table",
            ),
        )
        """
        _response = self._raw_client.runtime_graph_related(
            start=start,
            cursor=cursor,
            direction=direction,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            target_table=target_table,
            request_options=request_options,
        )
        return _response.data

    def graph_status_v1graph_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.graph_status_v1graph_status_get()
        """
        _response = self._raw_client.graph_status_v1graph_status_get(request_options=request_options)
        return _response.data

    def get_graph_system_v1graph_system_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_graph_system_v1graph_system_get()
        """
        _response = self._raw_client.get_graph_system_v1graph_system_get(request_options=request_options)
        return _response.data

    def patch_graph_system_v1graph_system_patch(
        self,
        *,
        graph_build_batch_size: int,
        graph_compaction_threshold: int,
        graph_edge_buffer_size: int,
        graph_maintenance_ingest_max_rows: int,
        graph_maintenance_interval_minutes: int,
        graph_max_overlay_memory_mb: int,
        graph_max_tx_delta_edges: int,
        graph_max_tx_delta_nodes: int,
        graph_memory_limit_mb: int,
        graph_oom_action: GraphSystemSettingsRequestGraphOomAction,
        graph_projection_retention_generations: int,
        graph_sync_batch_size: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        graph_build_batch_size : int

        graph_compaction_threshold : int

        graph_edge_buffer_size : int

        graph_maintenance_ingest_max_rows : int

        graph_maintenance_interval_minutes : int

        graph_max_overlay_memory_mb : int

        graph_max_tx_delta_edges : int

        graph_max_tx_delta_nodes : int

        graph_memory_limit_mb : int

        graph_oom_action : GraphSystemSettingsRequestGraphOomAction

        graph_projection_retention_generations : int

        graph_sync_batch_size : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi, GraphSystemSettingsRequestGraphOomAction

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.patch_graph_system_v1graph_system_patch(
            graph_build_batch_size=1,
            graph_compaction_threshold=1,
            graph_edge_buffer_size=1,
            graph_maintenance_ingest_max_rows=1,
            graph_maintenance_interval_minutes=1,
            graph_max_overlay_memory_mb=1,
            graph_max_tx_delta_edges=1,
            graph_max_tx_delta_nodes=1,
            graph_memory_limit_mb=1,
            graph_oom_action=GraphSystemSettingsRequestGraphOomAction.ERROR,
            graph_projection_retention_generations=1,
            graph_sync_batch_size=1,
        )
        """
        _response = self._raw_client.patch_graph_system_v1graph_system_patch(
            graph_build_batch_size=graph_build_batch_size,
            graph_compaction_threshold=graph_compaction_threshold,
            graph_edge_buffer_size=graph_edge_buffer_size,
            graph_maintenance_ingest_max_rows=graph_maintenance_ingest_max_rows,
            graph_maintenance_interval_minutes=graph_maintenance_interval_minutes,
            graph_max_overlay_memory_mb=graph_max_overlay_memory_mb,
            graph_max_tx_delta_edges=graph_max_tx_delta_edges,
            graph_max_tx_delta_nodes=graph_max_tx_delta_nodes,
            graph_memory_limit_mb=graph_memory_limit_mb,
            graph_oom_action=graph_oom_action,
            graph_projection_retention_generations=graph_projection_retention_generations,
            graph_sync_batch_size=graph_sync_batch_size,
            request_options=request_options,
        )
        return _response.data

    def healthz_v1healthz_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.healthz_v1healthz_get()
        """
        _response = self._raw_client.healthz_v1healthz_get(request_options=request_options)
        return _response.data

    def runtime_hybrid_graph_first(
        self,
        *,
        idempotency_key: typing.Optional[str] = None,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[HybridRequestDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        start: typing.Optional[EntityRef] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_limit: typing.Optional[int] = OMIT,
        weights: typing.Optional[typing.Dict[str, typing.Optional[float]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        idempotency_key : typing.Optional[str]

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        direction : typing.Optional[HybridRequestDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        start : typing.Optional[EntityRef]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_limit : typing.Optional[int]

        weights : typing.Optional[typing.Dict[str, typing.Optional[float]]]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_hybrid_graph_first()
        """
        _response = self._raw_client.runtime_hybrid_graph_first(
            idempotency_key=idempotency_key,
            config=config,
            cursor=cursor,
            direction=direction,
            embedding=embedding,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            start=start,
            text=text,
            use_credits=use_credits,
            vector_limit=vector_limit,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

    def runtime_hybrid_joint(
        self,
        *,
        idempotency_key: typing.Optional[str] = None,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[HybridRequestDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        start: typing.Optional[EntityRef] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_limit: typing.Optional[int] = OMIT,
        weights: typing.Optional[typing.Dict[str, typing.Optional[float]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        idempotency_key : typing.Optional[str]

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        direction : typing.Optional[HybridRequestDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        start : typing.Optional[EntityRef]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_limit : typing.Optional[int]

        weights : typing.Optional[typing.Dict[str, typing.Optional[float]]]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_hybrid_joint()
        """
        _response = self._raw_client.runtime_hybrid_joint(
            idempotency_key=idempotency_key,
            config=config,
            cursor=cursor,
            direction=direction,
            embedding=embedding,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            start=start,
            text=text,
            use_credits=use_credits,
            vector_limit=vector_limit,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

    def runtime_hybrid_vector_first(
        self,
        *,
        idempotency_key: typing.Optional[str] = None,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[HybridRequestDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        start: typing.Optional[EntityRef] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_limit: typing.Optional[int] = OMIT,
        weights: typing.Optional[typing.Dict[str, typing.Optional[float]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        idempotency_key : typing.Optional[str]

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        direction : typing.Optional[HybridRequestDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        start : typing.Optional[EntityRef]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_limit : typing.Optional[int]

        weights : typing.Optional[typing.Dict[str, typing.Optional[float]]]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_hybrid_vector_first()
        """
        _response = self._raw_client.runtime_hybrid_vector_first(
            idempotency_key=idempotency_key,
            config=config,
            cursor=cursor,
            direction=direction,
            embedding=embedding,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            start=start,
            text=text,
            use_credits=use_credits,
            vector_limit=vector_limit,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

    def metrics_v1metrics_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics_v1metrics_get()
        """
        _response = self._raw_client.metrics_v1metrics_get(request_options=request_options)
        return _response.data

    def readyz_v1readyz_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.readyz_v1readyz_get()
        """
        _response = self._raw_client.readyz_v1readyz_get(request_options=request_options)
        return _response.data

    def runtime_retrieval_readiness(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_retrieval_readiness()
        """
        _response = self._raw_client.runtime_retrieval_readiness(request_options=request_options)
        return _response.data

    def list_text_configurations_v1text_configurations_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_text_configurations_v1text_configurations_get()
        """
        _response = self._raw_client.list_text_configurations_v1text_configurations_get(request_options=request_options)
        return _response.data

    def create_text_configuration_v1text_configurations_post(
        self,
        *,
        name: str,
        search_kind: TextConfigurationCreateRequestSearchKind,
        table_name: str,
        default_limit: typing.Optional[int] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        max_limit: typing.Optional[int] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        row_id_column: typing.Optional[str] = OMIT,
        row_id_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        tsvector: typing.Optional[TextConfigurationCreateRequestTsvector] = OMIT,
        tsvector_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        name : str

        search_kind : TextConfigurationCreateRequestSearchKind

        table_name : str

        default_limit : typing.Optional[int]

        filter_columns : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]

        max_limit : typing.Optional[int]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        row_id_column : typing.Optional[str]

        row_id_columns : typing.Optional[typing.Sequence[str]]

        schema_name : typing.Optional[str]

        similarity_threshold : typing.Optional[float]

        text_column : typing.Optional[str]

        tsvector : typing.Optional[TextConfigurationCreateRequestTsvector]

        tsvector_column : typing.Optional[str]
            Legacy existing-column input. Prefer tsvector.mode=existing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi, TextConfigurationCreateRequestSearchKind

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_text_configuration_v1text_configurations_post(
            name="name",
            search_kind=TextConfigurationCreateRequestSearchKind.TSVECTOR,
            table_name="table_name",
        )
        """
        _response = self._raw_client.create_text_configuration_v1text_configurations_post(
            name=name,
            search_kind=search_kind,
            table_name=table_name,
            default_limit=default_limit,
            filter_columns=filter_columns,
            language=language,
            max_limit=max_limit,
            metadata_columns=metadata_columns,
            row_id_column=row_id_column,
            row_id_columns=row_id_columns,
            schema_name=schema_name,
            similarity_threshold=similarity_threshold,
            text_column=text_column,
            tsvector=tsvector,
            tsvector_column=tsvector_column,
            request_options=request_options,
        )
        return _response.data

    def get_text_configuration_v1text_configurations_config_id_get(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_text_configuration_v1text_configurations_config_id_get(
            config_id="config_id",
        )
        """
        _response = self._raw_client.get_text_configuration_v1text_configurations_config_id_get(
            config_id, request_options=request_options
        )
        return _response.data

    def delete_text_configuration_v1text_configurations_config_id_delete(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_text_configuration_v1text_configurations_config_id_delete(
            config_id="config_id",
        )
        """
        _response = self._raw_client.delete_text_configuration_v1text_configurations_config_id_delete(
            config_id, request_options=request_options
        )
        return _response.data

    def patch_text_configuration_v1text_configurations_config_id_patch(
        self,
        config_id: str,
        *,
        default_limit: typing.Optional[int] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        max_limit: typing.Optional[int] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        row_id_column: typing.Optional[str] = OMIT,
        row_id_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        table_name: typing.Optional[str] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        tsvector_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

        default_limit : typing.Optional[int]

        filter_columns : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]

        max_limit : typing.Optional[int]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        row_id_column : typing.Optional[str]

        row_id_columns : typing.Optional[typing.Sequence[str]]

        schema_name : typing.Optional[str]

        similarity_threshold : typing.Optional[float]

        table_name : typing.Optional[str]

        text_column : typing.Optional[str]

        tsvector_column : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.patch_text_configuration_v1text_configurations_config_id_patch(
            config_id="config_id",
        )
        """
        _response = self._raw_client.patch_text_configuration_v1text_configurations_config_id_patch(
            config_id,
            default_limit=default_limit,
            filter_columns=filter_columns,
            language=language,
            max_limit=max_limit,
            metadata_columns=metadata_columns,
            row_id_column=row_id_column,
            row_id_columns=row_id_columns,
            schema_name=schema_name,
            similarity_threshold=similarity_threshold,
            table_name=table_name,
            text_column=text_column,
            tsvector_column=tsvector_column,
            request_options=request_options,
        )
        return _response.data

    def text_configuration_diagnostics_v1text_configurations_config_id_diagnostics_get(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.text_configuration_diagnostics_v1text_configurations_config_id_diagnostics_get(
            config_id="config_id",
        )
        """
        _response = self._raw_client.text_configuration_diagnostics_v1text_configurations_config_id_diagnostics_get(
            config_id, request_options=request_options
        )
        return _response.data

    def reindex_text_configuration_v1text_configurations_config_id_reindex_post(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.reindex_text_configuration_v1text_configurations_config_id_reindex_post(
            config_id="config_id",
        )
        """
        _response = self._raw_client.reindex_text_configuration_v1text_configurations_config_id_reindex_post(
            config_id, request_options=request_options
        )
        return _response.data

    def discover_text_sources_v1text_discover_post(
        self,
        *,
        limit: typing.Optional[int] = OMIT,
        offset: typing.Optional[int] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        schema_name : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.discover_text_sources_v1text_discover_post()
        """
        _response = self._raw_client.discover_text_sources_v1text_discover_post(
            limit=limit, offset=offset, schema_name=schema_name, request_options=request_options
        )
        return _response.data

    def runtime_text_fuzzy(
        self,
        *,
        config: str,
        query: str,
        cursor: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        config : str

        query : str

        cursor : typing.Optional[str]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_text_fuzzy(
            config="config",
            query="query",
        )
        """
        _response = self._raw_client.runtime_text_fuzzy(
            config=config, query=query, cursor=cursor, filters=filters, limit=limit, request_options=request_options
        )
        return _response.data

    def list_text_operations_v1text_operations_get(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        kind: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        kind : typing.Optional[str]

        status : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_text_operations_v1text_operations_get()
        """
        _response = self._raw_client.list_text_operations_v1text_operations_get(
            limit=limit, cursor=cursor, kind=kind, status=status, request_options=request_options
        )
        return _response.data

    def get_text_operation_v1text_operations_operation_id_get(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        operation_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_text_operation_v1text_operations_operation_id_get(
            operation_id="operation_id",
        )
        """
        _response = self._raw_client.get_text_operation_v1text_operations_operation_id_get(
            operation_id, request_options=request_options
        )
        return _response.data

    def change_text_operation_v1text_operations_operation_id_action_post(
        self,
        operation_id: str,
        action: ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        operation_id : str

        action : ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import (
            ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.change_text_operation_v1text_operations_operation_id_action_post(
            operation_id="operation_id",
            action=ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction.CANCEL,
        )
        """
        _response = self._raw_client.change_text_operation_v1text_operations_operation_id_action_post(
            operation_id, action, request_options=request_options
        )
        return _response.data

    def preflight_text_configuration_v1text_preflight_post(
        self,
        *,
        name: str,
        search_kind: TextConfigurationCreateRequestSearchKind,
        table_name: str,
        default_limit: typing.Optional[int] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        max_limit: typing.Optional[int] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        row_id_column: typing.Optional[str] = OMIT,
        row_id_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        tsvector: typing.Optional[TextConfigurationCreateRequestTsvector] = OMIT,
        tsvector_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        name : str

        search_kind : TextConfigurationCreateRequestSearchKind

        table_name : str

        default_limit : typing.Optional[int]

        filter_columns : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]

        max_limit : typing.Optional[int]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        row_id_column : typing.Optional[str]

        row_id_columns : typing.Optional[typing.Sequence[str]]

        schema_name : typing.Optional[str]

        similarity_threshold : typing.Optional[float]

        text_column : typing.Optional[str]

        tsvector : typing.Optional[TextConfigurationCreateRequestTsvector]

        tsvector_column : typing.Optional[str]
            Legacy existing-column input. Prefer tsvector.mode=existing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi, TextConfigurationCreateRequestSearchKind

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.preflight_text_configuration_v1text_preflight_post(
            name="name",
            search_kind=TextConfigurationCreateRequestSearchKind.TSVECTOR,
            table_name="table_name",
        )
        """
        _response = self._raw_client.preflight_text_configuration_v1text_preflight_post(
            name=name,
            search_kind=search_kind,
            table_name=table_name,
            default_limit=default_limit,
            filter_columns=filter_columns,
            language=language,
            max_limit=max_limit,
            metadata_columns=metadata_columns,
            row_id_column=row_id_column,
            row_id_columns=row_id_columns,
            schema_name=schema_name,
            similarity_threshold=similarity_threshold,
            text_column=text_column,
            tsvector=tsvector,
            tsvector_column=tsvector_column,
            request_options=request_options,
        )
        return _response.data

    def runtime_text_tsvector(
        self,
        *,
        config: str,
        query: str,
        cursor: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        config : str

        query : str

        cursor : typing.Optional[str]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_text_tsvector(
            config="config",
            query="query",
        )
        """
        _response = self._raw_client.runtime_text_tsvector(
            config=config, query=query, cursor=cursor, filters=filters, limit=limit, request_options=request_options
        )
        return _response.data

    def runtime_vector_compatibility(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_vector_compatibility()
        """
        _response = self._raw_client.runtime_vector_compatibility(request_options=request_options)
        return _response.data

    def list_vector_configurations_v1vector_configurations_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_vector_configurations_v1vector_configurations_get()
        """
        _response = self._raw_client.list_vector_configurations_v1vector_configurations_get(
            request_options=request_options
        )
        return _response.data

    def create_vector_configuration_v1vector_configurations_post(
        self,
        *,
        dimensions: int,
        name: str,
        table_name: str,
        embedding_column: typing.Optional[str] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        index_kind: typing.Optional[VectorConfigurationCreateRequestIndexKind] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        metric: typing.Optional[VectorConfigurationCreateRequestMetric] = OMIT,
        row_id_column: typing.Optional[str] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        dimensions : int

        name : str

        table_name : str

        embedding_column : typing.Optional[str]

        filter_columns : typing.Optional[typing.Sequence[str]]

        index_kind : typing.Optional[VectorConfigurationCreateRequestIndexKind]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        metric : typing.Optional[VectorConfigurationCreateRequestMetric]

        row_id_column : typing.Optional[str]

        schema_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_vector_configuration_v1vector_configurations_post(
            dimensions=1,
            name="name",
            table_name="table_name",
        )
        """
        _response = self._raw_client.create_vector_configuration_v1vector_configurations_post(
            dimensions=dimensions,
            name=name,
            table_name=table_name,
            embedding_column=embedding_column,
            filter_columns=filter_columns,
            index_kind=index_kind,
            metadata_columns=metadata_columns,
            metric=metric,
            row_id_column=row_id_column,
            schema_name=schema_name,
            request_options=request_options,
        )
        return _response.data

    def get_vector_configuration_v1vector_configurations_config_id_get(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_vector_configuration_v1vector_configurations_config_id_get(
            config_id="config_id",
        )
        """
        _response = self._raw_client.get_vector_configuration_v1vector_configurations_config_id_get(
            config_id, request_options=request_options
        )
        return _response.data

    def delete_vector_configuration_v1vector_configurations_config_id_delete(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_vector_configuration_v1vector_configurations_config_id_delete(
            config_id="config_id",
        )
        """
        _response = self._raw_client.delete_vector_configuration_v1vector_configurations_config_id_delete(
            config_id, request_options=request_options
        )
        return _response.data

    def patch_vector_configuration_v1vector_configurations_config_id_patch(
        self,
        config_id: str,
        *,
        default_limit: typing.Optional[int] = OMIT,
        dimensions: typing.Optional[int] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        is_default: typing.Optional[bool] = OMIT,
        max_limit: typing.Optional[int] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        metric: typing.Optional[VectorConfigurationPatchRequestMetric] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

        default_limit : typing.Optional[int]

        dimensions : typing.Optional[int]

        filter_columns : typing.Optional[typing.Sequence[str]]

        is_default : typing.Optional[bool]

        max_limit : typing.Optional[int]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        metric : typing.Optional[VectorConfigurationPatchRequestMetric]

        name : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.patch_vector_configuration_v1vector_configurations_config_id_patch(
            config_id="config_id",
        )
        """
        _response = self._raw_client.patch_vector_configuration_v1vector_configurations_config_id_patch(
            config_id,
            default_limit=default_limit,
            dimensions=dimensions,
            filter_columns=filter_columns,
            is_default=is_default,
            max_limit=max_limit,
            metadata_columns=metadata_columns,
            metric=metric,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def runtime_vector_compatibility_engine(
        self, config_id: str, target_engine: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

        target_engine : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_vector_compatibility_engine(
            config_id="config_id",
            target_engine="target_engine",
        )
        """
        _response = self._raw_client.runtime_vector_compatibility_engine(
            config_id, target_engine, request_options=request_options
        )
        return _response.data

    def reindex_vector_configuration_v1vector_configurations_config_id_reindex_post(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.reindex_vector_configuration_v1vector_configurations_config_id_reindex_post(
            config_id="config_id",
        )
        """
        _response = self._raw_client.reindex_vector_configuration_v1vector_configurations_config_id_reindex_post(
            config_id, request_options=request_options
        )
        return _response.data

    def discover_vectors_v1vector_discover_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.discover_vectors_v1vector_discover_post()
        """
        _response = self._raw_client.discover_vectors_v1vector_discover_post(request_options=request_options)
        return _response.data

    def runtime_vector_search(
        self,
        *,
        idempotency_key: typing.Optional[str] = None,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        include_values: typing.Optional[bool] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_distance: typing.Optional[float] = OMIT,
        min_similarity: typing.Optional[float] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        idempotency_key : typing.Optional[str]

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        include_values : typing.Optional[bool]

        limit : typing.Optional[int]

        max_distance : typing.Optional[float]

        min_similarity : typing.Optional[float]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_vector_search()
        """
        _response = self._raw_client.runtime_vector_search(
            idempotency_key=idempotency_key,
            config=config,
            cursor=cursor,
            embedding=embedding,
            filters=filters,
            include_values=include_values,
            limit=limit,
            max_distance=max_distance,
            min_similarity=min_similarity,
            text=text,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    def runtime_vector_similar_to(
        self,
        *,
        row_id: str,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        include_values: typing.Optional[bool] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_distance: typing.Optional[float] = OMIT,
        min_similarity: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        row_id : str

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        include_values : typing.Optional[bool]

        limit : typing.Optional[int]

        max_distance : typing.Optional[float]

        min_similarity : typing.Optional[float]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.runtime_vector_similar_to(
            row_id="row_id",
        )
        """
        _response = self._raw_client.runtime_vector_similar_to(
            row_id=row_id,
            config=config,
            cursor=cursor,
            filters=filters,
            include_values=include_values,
            limit=limit,
            max_distance=max_distance,
            min_similarity=min_similarity,
            request_options=request_options,
        )
        return _response.data

    @property
    def context(self):
        if self._context is None:
            from .context.client import ContextClient

            self._context = ContextClient(client_wrapper=self._client_wrapper)
        return self._context

    @property
    def embeddings(self):
        if self._embeddings is None:
            from .embeddings.client import EmbeddingsClient

            self._embeddings = EmbeddingsClient(client_wrapper=self._client_wrapper)
        return self._embeddings

    @property
    def rows(self):
        if self._rows is None:
            from .rows.client import RowsClient

            self._rows = RowsClient(client_wrapper=self._client_wrapper)
        return self._rows


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    polygres_api_version : typing.Optional[str]
    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        token="YOUR_TOKEN",
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
        polygres_api_version: typing.Optional[str] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=base_url,
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
            polygres_api_version=polygres_api_version,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._context: typing.Optional[AsyncContextClient] = None
        self._embeddings: typing.Optional[AsyncEmbeddingsClient] = None
        self._rows: typing.Optional[AsyncRowsClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def runtime_connection_info_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_connection_info_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_connection_info_get(request_options=request_options)
        return _response.data

    async def build_graph_v1graph_build_post(
        self, *, concurrent: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        concurrent : typing.Optional[bool]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.build_graph_v1graph_build_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.build_graph_v1graph_build_post(
            concurrent=concurrent, request_options=request_options
        )
        return _response.data

    async def get_graph_configuration_v1graph_configuration_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_graph_configuration_v1graph_configuration_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_graph_configuration_v1graph_configuration_get(
            request_options=request_options
        )
        return _response.data

    async def put_graph_configuration_v1graph_configuration_put(
        self,
        *,
        filter_columns: typing.Optional[typing.Sequence[GraphFilterColumnRequest]] = OMIT,
        registered_relationships: typing.Optional[typing.Sequence[GraphRegisteredRelationshipRequest]] = OMIT,
        registered_tables: typing.Optional[typing.Sequence[GraphRegisteredTableRequest]] = OMIT,
        runtime_settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        filter_columns : typing.Optional[typing.Sequence[GraphFilterColumnRequest]]

        registered_relationships : typing.Optional[typing.Sequence[GraphRegisteredRelationshipRequest]]

        registered_tables : typing.Optional[typing.Sequence[GraphRegisteredTableRequest]]

        runtime_settings : typing.Optional[typing.Dict[str, typing.Any]]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.put_graph_configuration_v1graph_configuration_put()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_graph_configuration_v1graph_configuration_put(
            filter_columns=filter_columns,
            registered_relationships=registered_relationships,
            registered_tables=registered_tables,
            runtime_settings=runtime_settings,
            request_options=request_options,
        )
        return _response.data

    async def runtime_graph_connection(
        self,
        *,
        entities: typing.Sequence[EntityRef],
        direction: typing.Optional[GraphConnectionRequestDirection] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        entities : typing.Sequence[EntityRef]

        direction : typing.Optional[GraphConnectionRequestDirection]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, EntityRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_graph_connection(
                entities=[
                    EntityRef(
                        id="id",
                        schema="schema",
                        table="table",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_graph_connection(
            entities=entities,
            direction=direction,
            max_depth=max_depth,
            relationship_types=relationship_types,
            request_options=request_options,
        )
        return _response.data

    async def discover_graph_v1graph_discover_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discover_graph_v1graph_discover_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.discover_graph_v1graph_discover_post(request_options=request_options)
        return _response.data

    async def runtime_graph_expand(
        self,
        *,
        start: EntityRef,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[GraphExpandRequestDirection] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        target_table: typing.Optional[GraphTableRef] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        start : EntityRef

        cursor : typing.Optional[str]

        direction : typing.Optional[GraphExpandRequestDirection]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        target_table : typing.Optional[GraphTableRef]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, EntityRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_graph_expand(
                start=EntityRef(
                    id="id",
                    schema="schema",
                    table="table",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_graph_expand(
            start=start,
            cursor=cursor,
            direction=direction,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            target_table=target_table,
            request_options=request_options,
        )
        return _response.data

    async def graph_maintenance_v1graph_maintenance_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.graph_maintenance_v1graph_maintenance_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.graph_maintenance_v1graph_maintenance_post(request_options=request_options)
        return _response.data

    async def runtime_graph_neighborhood(
        self,
        *,
        start: EntityRef,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[GraphExpandRequestDirection] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        target_table: typing.Optional[GraphTableRef] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        start : EntityRef

        cursor : typing.Optional[str]

        direction : typing.Optional[GraphExpandRequestDirection]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        target_table : typing.Optional[GraphTableRef]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, EntityRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_graph_neighborhood(
                start=EntityRef(
                    id="id",
                    schema="schema",
                    table="table",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_graph_neighborhood(
            start=start,
            cursor=cursor,
            direction=direction,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            target_table=target_table,
            request_options=request_options,
        )
        return _response.data

    async def runtime_graph_path(
        self,
        *,
        source: EntityRef,
        target: EntityRef,
        direction: typing.Optional[GraphPathRequestDirection] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        source : EntityRef

        target : EntityRef

        direction : typing.Optional[GraphPathRequestDirection]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, EntityRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_graph_path(
                source=EntityRef(
                    id="id",
                    schema="schema",
                    table="table",
                ),
                target=EntityRef(
                    id="id",
                    schema="schema",
                    table="table",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_graph_path(
            source=source,
            target=target,
            direction=direction,
            max_depth=max_depth,
            relationship_types=relationship_types,
            request_options=request_options,
        )
        return _response.data

    async def runtime_graph_related(
        self,
        *,
        start: EntityRef,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[GraphExpandRequestDirection] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        target_table: typing.Optional[GraphTableRef] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        start : EntityRef

        cursor : typing.Optional[str]

        direction : typing.Optional[GraphExpandRequestDirection]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        target_table : typing.Optional[GraphTableRef]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, EntityRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_graph_related(
                start=EntityRef(
                    id="id",
                    schema="schema",
                    table="table",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_graph_related(
            start=start,
            cursor=cursor,
            direction=direction,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            target_table=target_table,
            request_options=request_options,
        )
        return _response.data

    async def graph_status_v1graph_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.graph_status_v1graph_status_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.graph_status_v1graph_status_get(request_options=request_options)
        return _response.data

    async def get_graph_system_v1graph_system_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_graph_system_v1graph_system_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_graph_system_v1graph_system_get(request_options=request_options)
        return _response.data

    async def patch_graph_system_v1graph_system_patch(
        self,
        *,
        graph_build_batch_size: int,
        graph_compaction_threshold: int,
        graph_edge_buffer_size: int,
        graph_maintenance_ingest_max_rows: int,
        graph_maintenance_interval_minutes: int,
        graph_max_overlay_memory_mb: int,
        graph_max_tx_delta_edges: int,
        graph_max_tx_delta_nodes: int,
        graph_memory_limit_mb: int,
        graph_oom_action: GraphSystemSettingsRequestGraphOomAction,
        graph_projection_retention_generations: int,
        graph_sync_batch_size: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        graph_build_batch_size : int

        graph_compaction_threshold : int

        graph_edge_buffer_size : int

        graph_maintenance_ingest_max_rows : int

        graph_maintenance_interval_minutes : int

        graph_max_overlay_memory_mb : int

        graph_max_tx_delta_edges : int

        graph_max_tx_delta_nodes : int

        graph_memory_limit_mb : int

        graph_oom_action : GraphSystemSettingsRequestGraphOomAction

        graph_projection_retention_generations : int

        graph_sync_batch_size : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GraphSystemSettingsRequestGraphOomAction

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.patch_graph_system_v1graph_system_patch(
                graph_build_batch_size=1,
                graph_compaction_threshold=1,
                graph_edge_buffer_size=1,
                graph_maintenance_ingest_max_rows=1,
                graph_maintenance_interval_minutes=1,
                graph_max_overlay_memory_mb=1,
                graph_max_tx_delta_edges=1,
                graph_max_tx_delta_nodes=1,
                graph_memory_limit_mb=1,
                graph_oom_action=GraphSystemSettingsRequestGraphOomAction.ERROR,
                graph_projection_retention_generations=1,
                graph_sync_batch_size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_graph_system_v1graph_system_patch(
            graph_build_batch_size=graph_build_batch_size,
            graph_compaction_threshold=graph_compaction_threshold,
            graph_edge_buffer_size=graph_edge_buffer_size,
            graph_maintenance_ingest_max_rows=graph_maintenance_ingest_max_rows,
            graph_maintenance_interval_minutes=graph_maintenance_interval_minutes,
            graph_max_overlay_memory_mb=graph_max_overlay_memory_mb,
            graph_max_tx_delta_edges=graph_max_tx_delta_edges,
            graph_max_tx_delta_nodes=graph_max_tx_delta_nodes,
            graph_memory_limit_mb=graph_memory_limit_mb,
            graph_oom_action=graph_oom_action,
            graph_projection_retention_generations=graph_projection_retention_generations,
            graph_sync_batch_size=graph_sync_batch_size,
            request_options=request_options,
        )
        return _response.data

    async def healthz_v1healthz_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.healthz_v1healthz_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.healthz_v1healthz_get(request_options=request_options)
        return _response.data

    async def runtime_hybrid_graph_first(
        self,
        *,
        idempotency_key: typing.Optional[str] = None,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[HybridRequestDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        start: typing.Optional[EntityRef] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_limit: typing.Optional[int] = OMIT,
        weights: typing.Optional[typing.Dict[str, typing.Optional[float]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        idempotency_key : typing.Optional[str]

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        direction : typing.Optional[HybridRequestDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        start : typing.Optional[EntityRef]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_limit : typing.Optional[int]

        weights : typing.Optional[typing.Dict[str, typing.Optional[float]]]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_hybrid_graph_first()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_hybrid_graph_first(
            idempotency_key=idempotency_key,
            config=config,
            cursor=cursor,
            direction=direction,
            embedding=embedding,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            start=start,
            text=text,
            use_credits=use_credits,
            vector_limit=vector_limit,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

    async def runtime_hybrid_joint(
        self,
        *,
        idempotency_key: typing.Optional[str] = None,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[HybridRequestDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        start: typing.Optional[EntityRef] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_limit: typing.Optional[int] = OMIT,
        weights: typing.Optional[typing.Dict[str, typing.Optional[float]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        idempotency_key : typing.Optional[str]

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        direction : typing.Optional[HybridRequestDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        start : typing.Optional[EntityRef]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_limit : typing.Optional[int]

        weights : typing.Optional[typing.Dict[str, typing.Optional[float]]]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_hybrid_joint()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_hybrid_joint(
            idempotency_key=idempotency_key,
            config=config,
            cursor=cursor,
            direction=direction,
            embedding=embedding,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            start=start,
            text=text,
            use_credits=use_credits,
            vector_limit=vector_limit,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

    async def runtime_hybrid_vector_first(
        self,
        *,
        idempotency_key: typing.Optional[str] = None,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        direction: typing.Optional[HybridRequestDirection] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_depth: typing.Optional[int] = OMIT,
        relationship_types: typing.Optional[typing.Sequence[str]] = OMIT,
        start: typing.Optional[EntityRef] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        vector_limit: typing.Optional[int] = OMIT,
        weights: typing.Optional[typing.Dict[str, typing.Optional[float]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        idempotency_key : typing.Optional[str]

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        direction : typing.Optional[HybridRequestDirection]

        embedding : typing.Optional[typing.Sequence[float]]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        max_depth : typing.Optional[int]

        relationship_types : typing.Optional[typing.Sequence[str]]

        start : typing.Optional[EntityRef]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

        vector_limit : typing.Optional[int]

        weights : typing.Optional[typing.Dict[str, typing.Optional[float]]]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_hybrid_vector_first()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_hybrid_vector_first(
            idempotency_key=idempotency_key,
            config=config,
            cursor=cursor,
            direction=direction,
            embedding=embedding,
            filters=filters,
            limit=limit,
            max_depth=max_depth,
            relationship_types=relationship_types,
            start=start,
            text=text,
            use_credits=use_credits,
            vector_limit=vector_limit,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

    async def metrics_v1metrics_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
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
            await client.metrics_v1metrics_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.metrics_v1metrics_get(request_options=request_options)
        return _response.data

    async def readyz_v1readyz_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.readyz_v1readyz_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.readyz_v1readyz_get(request_options=request_options)
        return _response.data

    async def runtime_retrieval_readiness(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_retrieval_readiness()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_retrieval_readiness(request_options=request_options)
        return _response.data

    async def list_text_configurations_v1text_configurations_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_text_configurations_v1text_configurations_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_text_configurations_v1text_configurations_get(
            request_options=request_options
        )
        return _response.data

    async def create_text_configuration_v1text_configurations_post(
        self,
        *,
        name: str,
        search_kind: TextConfigurationCreateRequestSearchKind,
        table_name: str,
        default_limit: typing.Optional[int] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        max_limit: typing.Optional[int] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        row_id_column: typing.Optional[str] = OMIT,
        row_id_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        tsvector: typing.Optional[TextConfigurationCreateRequestTsvector] = OMIT,
        tsvector_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        name : str

        search_kind : TextConfigurationCreateRequestSearchKind

        table_name : str

        default_limit : typing.Optional[int]

        filter_columns : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]

        max_limit : typing.Optional[int]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        row_id_column : typing.Optional[str]

        row_id_columns : typing.Optional[typing.Sequence[str]]

        schema_name : typing.Optional[str]

        similarity_threshold : typing.Optional[float]

        text_column : typing.Optional[str]

        tsvector : typing.Optional[TextConfigurationCreateRequestTsvector]

        tsvector_column : typing.Optional[str]
            Legacy existing-column input. Prefer tsvector.mode=existing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TextConfigurationCreateRequestSearchKind

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_text_configuration_v1text_configurations_post(
                name="name",
                search_kind=TextConfigurationCreateRequestSearchKind.TSVECTOR,
                table_name="table_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_text_configuration_v1text_configurations_post(
            name=name,
            search_kind=search_kind,
            table_name=table_name,
            default_limit=default_limit,
            filter_columns=filter_columns,
            language=language,
            max_limit=max_limit,
            metadata_columns=metadata_columns,
            row_id_column=row_id_column,
            row_id_columns=row_id_columns,
            schema_name=schema_name,
            similarity_threshold=similarity_threshold,
            text_column=text_column,
            tsvector=tsvector,
            tsvector_column=tsvector_column,
            request_options=request_options,
        )
        return _response.data

    async def get_text_configuration_v1text_configurations_config_id_get(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_text_configuration_v1text_configurations_config_id_get(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text_configuration_v1text_configurations_config_id_get(
            config_id, request_options=request_options
        )
        return _response.data

    async def delete_text_configuration_v1text_configurations_config_id_delete(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_text_configuration_v1text_configurations_config_id_delete(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_text_configuration_v1text_configurations_config_id_delete(
            config_id, request_options=request_options
        )
        return _response.data

    async def patch_text_configuration_v1text_configurations_config_id_patch(
        self,
        config_id: str,
        *,
        default_limit: typing.Optional[int] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        max_limit: typing.Optional[int] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        row_id_column: typing.Optional[str] = OMIT,
        row_id_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        table_name: typing.Optional[str] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        tsvector_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

        default_limit : typing.Optional[int]

        filter_columns : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]

        max_limit : typing.Optional[int]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        row_id_column : typing.Optional[str]

        row_id_columns : typing.Optional[typing.Sequence[str]]

        schema_name : typing.Optional[str]

        similarity_threshold : typing.Optional[float]

        table_name : typing.Optional[str]

        text_column : typing.Optional[str]

        tsvector_column : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.patch_text_configuration_v1text_configurations_config_id_patch(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_text_configuration_v1text_configurations_config_id_patch(
            config_id,
            default_limit=default_limit,
            filter_columns=filter_columns,
            language=language,
            max_limit=max_limit,
            metadata_columns=metadata_columns,
            row_id_column=row_id_column,
            row_id_columns=row_id_columns,
            schema_name=schema_name,
            similarity_threshold=similarity_threshold,
            table_name=table_name,
            text_column=text_column,
            tsvector_column=tsvector_column,
            request_options=request_options,
        )
        return _response.data

    async def text_configuration_diagnostics_v1text_configurations_config_id_diagnostics_get(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.text_configuration_diagnostics_v1text_configurations_config_id_diagnostics_get(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.text_configuration_diagnostics_v1text_configurations_config_id_diagnostics_get(
                config_id, request_options=request_options
            )
        )
        return _response.data

    async def reindex_text_configuration_v1text_configurations_config_id_reindex_post(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.reindex_text_configuration_v1text_configurations_config_id_reindex_post(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reindex_text_configuration_v1text_configurations_config_id_reindex_post(
            config_id, request_options=request_options
        )
        return _response.data

    async def discover_text_sources_v1text_discover_post(
        self,
        *,
        limit: typing.Optional[int] = OMIT,
        offset: typing.Optional[int] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        schema_name : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discover_text_sources_v1text_discover_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.discover_text_sources_v1text_discover_post(
            limit=limit, offset=offset, schema_name=schema_name, request_options=request_options
        )
        return _response.data

    async def runtime_text_fuzzy(
        self,
        *,
        config: str,
        query: str,
        cursor: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        config : str

        query : str

        cursor : typing.Optional[str]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_text_fuzzy(
                config="config",
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_text_fuzzy(
            config=config, query=query, cursor=cursor, filters=filters, limit=limit, request_options=request_options
        )
        return _response.data

    async def list_text_operations_v1text_operations_get(
        self,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        kind: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        cursor : typing.Optional[str]

        kind : typing.Optional[str]

        status : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_text_operations_v1text_operations_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_text_operations_v1text_operations_get(
            limit=limit, cursor=cursor, kind=kind, status=status, request_options=request_options
        )
        return _response.data

    async def get_text_operation_v1text_operations_operation_id_get(
        self, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        operation_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_text_operation_v1text_operations_operation_id_get(
                operation_id="operation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text_operation_v1text_operations_operation_id_get(
            operation_id, request_options=request_options
        )
        return _response.data

    async def change_text_operation_v1text_operations_operation_id_action_post(
        self,
        operation_id: str,
        action: ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        operation_id : str

        action : ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.change_text_operation_v1text_operations_operation_id_action_post(
                operation_id="operation_id",
                action=ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction.CANCEL,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_text_operation_v1text_operations_operation_id_action_post(
            operation_id, action, request_options=request_options
        )
        return _response.data

    async def preflight_text_configuration_v1text_preflight_post(
        self,
        *,
        name: str,
        search_kind: TextConfigurationCreateRequestSearchKind,
        table_name: str,
        default_limit: typing.Optional[int] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        max_limit: typing.Optional[int] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        row_id_column: typing.Optional[str] = OMIT,
        row_id_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        similarity_threshold: typing.Optional[float] = OMIT,
        text_column: typing.Optional[str] = OMIT,
        tsvector: typing.Optional[TextConfigurationCreateRequestTsvector] = OMIT,
        tsvector_column: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        name : str

        search_kind : TextConfigurationCreateRequestSearchKind

        table_name : str

        default_limit : typing.Optional[int]

        filter_columns : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]

        max_limit : typing.Optional[int]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        row_id_column : typing.Optional[str]

        row_id_columns : typing.Optional[typing.Sequence[str]]

        schema_name : typing.Optional[str]

        similarity_threshold : typing.Optional[float]

        text_column : typing.Optional[str]

        tsvector : typing.Optional[TextConfigurationCreateRequestTsvector]

        tsvector_column : typing.Optional[str]
            Legacy existing-column input. Prefer tsvector.mode=existing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TextConfigurationCreateRequestSearchKind

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.preflight_text_configuration_v1text_preflight_post(
                name="name",
                search_kind=TextConfigurationCreateRequestSearchKind.TSVECTOR,
                table_name="table_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preflight_text_configuration_v1text_preflight_post(
            name=name,
            search_kind=search_kind,
            table_name=table_name,
            default_limit=default_limit,
            filter_columns=filter_columns,
            language=language,
            max_limit=max_limit,
            metadata_columns=metadata_columns,
            row_id_column=row_id_column,
            row_id_columns=row_id_columns,
            schema_name=schema_name,
            similarity_threshold=similarity_threshold,
            text_column=text_column,
            tsvector=tsvector,
            tsvector_column=tsvector_column,
            request_options=request_options,
        )
        return _response.data

    async def runtime_text_tsvector(
        self,
        *,
        config: str,
        query: str,
        cursor: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        config : str

        query : str

        cursor : typing.Optional[str]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_text_tsvector(
                config="config",
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_text_tsvector(
            config=config, query=query, cursor=cursor, filters=filters, limit=limit, request_options=request_options
        )
        return _response.data

    async def runtime_vector_compatibility(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_vector_compatibility()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_vector_compatibility(request_options=request_options)
        return _response.data

    async def list_vector_configurations_v1vector_configurations_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_vector_configurations_v1vector_configurations_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_vector_configurations_v1vector_configurations_get(
            request_options=request_options
        )
        return _response.data

    async def create_vector_configuration_v1vector_configurations_post(
        self,
        *,
        dimensions: int,
        name: str,
        table_name: str,
        embedding_column: typing.Optional[str] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        index_kind: typing.Optional[VectorConfigurationCreateRequestIndexKind] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        metric: typing.Optional[VectorConfigurationCreateRequestMetric] = OMIT,
        row_id_column: typing.Optional[str] = OMIT,
        schema_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        dimensions : int

        name : str

        table_name : str

        embedding_column : typing.Optional[str]

        filter_columns : typing.Optional[typing.Sequence[str]]

        index_kind : typing.Optional[VectorConfigurationCreateRequestIndexKind]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        metric : typing.Optional[VectorConfigurationCreateRequestMetric]

        row_id_column : typing.Optional[str]

        schema_name : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_vector_configuration_v1vector_configurations_post(
                dimensions=1,
                name="name",
                table_name="table_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_vector_configuration_v1vector_configurations_post(
            dimensions=dimensions,
            name=name,
            table_name=table_name,
            embedding_column=embedding_column,
            filter_columns=filter_columns,
            index_kind=index_kind,
            metadata_columns=metadata_columns,
            metric=metric,
            row_id_column=row_id_column,
            schema_name=schema_name,
            request_options=request_options,
        )
        return _response.data

    async def get_vector_configuration_v1vector_configurations_config_id_get(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_vector_configuration_v1vector_configurations_config_id_get(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vector_configuration_v1vector_configurations_config_id_get(
            config_id, request_options=request_options
        )
        return _response.data

    async def delete_vector_configuration_v1vector_configurations_config_id_delete(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_vector_configuration_v1vector_configurations_config_id_delete(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vector_configuration_v1vector_configurations_config_id_delete(
            config_id, request_options=request_options
        )
        return _response.data

    async def patch_vector_configuration_v1vector_configurations_config_id_patch(
        self,
        config_id: str,
        *,
        default_limit: typing.Optional[int] = OMIT,
        dimensions: typing.Optional[int] = OMIT,
        filter_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        is_default: typing.Optional[bool] = OMIT,
        max_limit: typing.Optional[int] = OMIT,
        metadata_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        metric: typing.Optional[VectorConfigurationPatchRequestMetric] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

        default_limit : typing.Optional[int]

        dimensions : typing.Optional[int]

        filter_columns : typing.Optional[typing.Sequence[str]]

        is_default : typing.Optional[bool]

        max_limit : typing.Optional[int]

        metadata_columns : typing.Optional[typing.Sequence[str]]

        metric : typing.Optional[VectorConfigurationPatchRequestMetric]

        name : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.patch_vector_configuration_v1vector_configurations_config_id_patch(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_vector_configuration_v1vector_configurations_config_id_patch(
            config_id,
            default_limit=default_limit,
            dimensions=dimensions,
            filter_columns=filter_columns,
            is_default=is_default,
            max_limit=max_limit,
            metadata_columns=metadata_columns,
            metric=metric,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def runtime_vector_compatibility_engine(
        self, config_id: str, target_engine: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

        target_engine : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_vector_compatibility_engine(
                config_id="config_id",
                target_engine="target_engine",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_vector_compatibility_engine(
            config_id, target_engine, request_options=request_options
        )
        return _response.data

    async def reindex_vector_configuration_v1vector_configurations_config_id_reindex_post(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        config_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.reindex_vector_configuration_v1vector_configurations_config_id_reindex_post(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reindex_vector_configuration_v1vector_configurations_config_id_reindex_post(
            config_id, request_options=request_options
        )
        return _response.data

    async def discover_vectors_v1vector_discover_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discover_vectors_v1vector_discover_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.discover_vectors_v1vector_discover_post(request_options=request_options)
        return _response.data

    async def runtime_vector_search(
        self,
        *,
        idempotency_key: typing.Optional[str] = None,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        embedding: typing.Optional[typing.Sequence[float]] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        include_values: typing.Optional[bool] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_distance: typing.Optional[float] = OMIT,
        min_similarity: typing.Optional[float] = OMIT,
        text: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        idempotency_key : typing.Optional[str]

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        embedding : typing.Optional[typing.Sequence[float]]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        include_values : typing.Optional[bool]

        limit : typing.Optional[int]

        max_distance : typing.Optional[float]

        min_similarity : typing.Optional[float]

        text : typing.Optional[str]

        use_credits : typing.Optional[bool]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_vector_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_vector_search(
            idempotency_key=idempotency_key,
            config=config,
            cursor=cursor,
            embedding=embedding,
            filters=filters,
            include_values=include_values,
            limit=limit,
            max_distance=max_distance,
            min_similarity=min_similarity,
            text=text,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    async def runtime_vector_similar_to(
        self,
        *,
        row_id: str,
        config: typing.Optional[str] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        include_values: typing.Optional[bool] = OMIT,
        limit: typing.Optional[int] = OMIT,
        max_distance: typing.Optional[float] = OMIT,
        min_similarity: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        row_id : str

        config : typing.Optional[str]

        cursor : typing.Optional[str]

        filters : typing.Optional[typing.Dict[str, typing.Any]]

        include_values : typing.Optional[bool]

        limit : typing.Optional[int]

        max_distance : typing.Optional[float]

        min_similarity : typing.Optional[float]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runtime_vector_similar_to(
                row_id="row_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_vector_similar_to(
            row_id=row_id,
            config=config,
            cursor=cursor,
            filters=filters,
            include_values=include_values,
            limit=limit,
            max_distance=max_distance,
            min_similarity=min_similarity,
            request_options=request_options,
        )
        return _response.data

    @property
    def context(self):
        if self._context is None:
            from .context.client import AsyncContextClient

            self._context = AsyncContextClient(client_wrapper=self._client_wrapper)
        return self._context

    @property
    def embeddings(self):
        if self._embeddings is None:
            from .embeddings.client import AsyncEmbeddingsClient

            self._embeddings = AsyncEmbeddingsClient(client_wrapper=self._client_wrapper)
        return self._embeddings

    @property
    def rows(self):
        if self._rows is None:
            from .rows.client import AsyncRowsClient

            self._rows = AsyncRowsClient(client_wrapper=self._client_wrapper)
        return self._rows
