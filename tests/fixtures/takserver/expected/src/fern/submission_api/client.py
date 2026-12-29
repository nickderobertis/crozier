

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_connection_modify_result import ApiResponseConnectionModifyResult
from ..types.api_response_data_feed import ApiResponseDataFeed
from ..types.api_response_input import ApiResponseInput
from ..types.api_response_input_metric import ApiResponseInputMetric
from ..types.api_response_map_string_integer import ApiResponseMapStringInteger
from ..types.api_response_messaging_config_info import ApiResponseMessagingConfigInfo
from ..types.api_response_sorted_set_input_metric import ApiResponseSortedSetInputMetric
from ..types.api_response_string import ApiResponseString
from ..types.data_feed_auth import DataFeedAuth
from ..types.filter import Filter
from ..types.input_auth import InputAuth
from .raw_client import AsyncRawSubmissionApiClient, RawSubmissionApiClient


OMIT = typing.cast(typing.Any, ...)


class SubmissionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSubmissionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSubmissionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSubmissionApiClient
        """
        return self._raw_client

    def modify_input(
        self,
        id: str,
        *,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[InputAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseConnectionModifyResult:
        """
        Parameters
        ----------
        id : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[InputAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConnectionModifyResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.modify_input(
            id="id",
        )
        """
        _response = self._raw_client.modify_input(
            id,
            filtergroup=filtergroup,
            filter=filter,
            auth=auth,
            auth_required=auth_required,
            name=name,
            protocol=protocol,
            port=port,
            group=group,
            iface=iface,
            archive=archive,
            anongroup=anongroup,
            archive_only=archive_only,
            core_version=core_version,
            sync_cache_retention_seconds=sync_cache_retention_seconds,
            max_message_read_size_bytes=max_message_read_size_bytes,
            core_version2tls_versions=core_version2tls_versions,
            federated=federated,
            binary_payload_websocket_only=binary_payload_websocket_only,
            quic_connection_timeout_seconds=quic_connection_timeout_seconds,
            request_options=request_options,
        )
        return _response.data

    def enable_store_forward_chat(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.enable_store_forward_chat()
        """
        _response = self._raw_client.enable_store_forward_chat(request_options=request_options)
        return _response.data

    def disable_store_forward_chat(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.disable_store_forward_chat()
        """
        _response = self._raw_client.disable_store_forward_chat(request_options=request_options)
        return _response.data

    def get_config_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMessagingConfigInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMessagingConfigInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.get_config_info()
        """
        _response = self._raw_client.get_config_info(request_options=request_options)
        return _response.data

    def modify_config_info(
        self,
        *,
        latest_sa: typing.Optional[bool] = OMIT,
        num_db_connections: typing.Optional[int] = OMIT,
        num_auto_db_connections: typing.Optional[int] = OMIT,
        connection_pool_auto_size: typing.Optional[bool] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        db_username: typing.Optional[str] = OMIT,
        db_password: typing.Optional[str] = OMIT,
        db_url: typing.Optional[str] = OMIT,
        ssl_enabled: typing.Optional[bool] = OMIT,
        ssl_mode: typing.Optional[str] = OMIT,
        ssl_cert: typing.Optional[str] = OMIT,
        ssl_key: typing.Optional[str] = OMIT,
        ssl_root_cert: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        latest_sa : typing.Optional[bool]

        num_db_connections : typing.Optional[int]

        num_auto_db_connections : typing.Optional[int]

        connection_pool_auto_size : typing.Optional[bool]

        archive : typing.Optional[bool]

        db_username : typing.Optional[str]

        db_password : typing.Optional[str]

        db_url : typing.Optional[str]

        ssl_enabled : typing.Optional[bool]

        ssl_mode : typing.Optional[str]

        ssl_cert : typing.Optional[str]

        ssl_key : typing.Optional[str]

        ssl_root_cert : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.modify_config_info()
        """
        _response = self._raw_client.modify_config_info(
            latest_sa=latest_sa,
            num_db_connections=num_db_connections,
            num_auto_db_connections=num_auto_db_connections,
            connection_pool_auto_size=connection_pool_auto_size,
            archive=archive,
            db_username=db_username,
            db_password=db_password,
            db_url=db_url,
            ssl_enabled=ssl_enabled,
            ssl_mode=ssl_mode,
            ssl_cert=ssl_cert,
            ssl_key=ssl_key,
            ssl_root_cert=ssl_root_cert,
            request_options=request_options,
        )
        return _response.data

    def get_data_feed(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseDataFeed:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.get_data_feed(
            name="name",
        )
        """
        _response = self._raw_client.get_data_feed(name, request_options=request_options)
        return _response.data

    def modify_data_feed(
        self,
        name_: str,
        *,
        uuid_: str,
        type: str,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[DataFeedAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        tag: typing.Optional[typing.Sequence[str]] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseDataFeed:
        """
        Parameters
        ----------
        name_ : str

        uuid_ : str

        type : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[DataFeedAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        tag : typing.Optional[typing.Sequence[str]]

        sync : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.modify_data_feed(
            name_="name",
            uuid_="uuid",
            type="type",
        )
        """
        _response = self._raw_client.modify_data_feed(
            name_,
            uuid_=uuid_,
            type=type,
            filtergroup=filtergroup,
            filter=filter,
            auth=auth,
            auth_required=auth_required,
            name=name,
            protocol=protocol,
            port=port,
            group=group,
            iface=iface,
            archive=archive,
            anongroup=anongroup,
            archive_only=archive_only,
            core_version=core_version,
            sync_cache_retention_seconds=sync_cache_retention_seconds,
            max_message_read_size_bytes=max_message_read_size_bytes,
            core_version2tls_versions=core_version2tls_versions,
            federated=federated,
            binary_payload_websocket_only=binary_payload_websocket_only,
            quic_connection_timeout_seconds=quic_connection_timeout_seconds,
            tag=tag,
            sync=sync,
            request_options=request_options,
        )
        return _response.data

    def delete_data_feed(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseDataFeed:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.delete_data_feed(
            name="name",
        )
        """
        _response = self._raw_client.delete_data_feed(name, request_options=request_options)
        return _response.data

    def get_input_metrics(
        self,
        *,
        exclude_data_feeds: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSortedSetInputMetric:
        """
        Parameters
        ----------
        exclude_data_feeds : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetInputMetric
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.get_input_metrics()
        """
        _response = self._raw_client.get_input_metrics(
            exclude_data_feeds=exclude_data_feeds, request_options=request_options
        )
        return _response.data

    def create_input(
        self,
        *,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[InputAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseInput:
        """
        Parameters
        ----------
        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[InputAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInput
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.create_input()
        """
        _response = self._raw_client.create_input(
            filtergroup=filtergroup,
            filter=filter,
            auth=auth,
            auth_required=auth_required,
            name=name,
            protocol=protocol,
            port=port,
            group=group,
            iface=iface,
            archive=archive,
            anongroup=anongroup,
            archive_only=archive_only,
            core_version=core_version,
            sync_cache_retention_seconds=sync_cache_retention_seconds,
            max_message_read_size_bytes=max_message_read_size_bytes,
            core_version2tls_versions=core_version2tls_versions,
            federated=federated,
            binary_payload_websocket_only=binary_payload_websocket_only,
            quic_connection_timeout_seconds=quic_connection_timeout_seconds,
            request_options=request_options,
        )
        return _response.data

    def create_data_feed(
        self,
        *,
        uuid_: str,
        type: str,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[DataFeedAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        tag: typing.Optional[typing.Sequence[str]] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseDataFeed:
        """
        Parameters
        ----------
        uuid_ : str

        type : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[DataFeedAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        tag : typing.Optional[typing.Sequence[str]]

        sync : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.create_data_feed(
            uuid_="uuid",
            type="type",
        )
        """
        _response = self._raw_client.create_data_feed(
            uuid_=uuid_,
            type=type,
            filtergroup=filtergroup,
            filter=filter,
            auth=auth,
            auth_required=auth_required,
            name=name,
            protocol=protocol,
            port=port,
            group=group,
            iface=iface,
            archive=archive,
            anongroup=anongroup,
            archive_only=archive_only,
            core_version=core_version,
            sync_cache_retention_seconds=sync_cache_retention_seconds,
            max_message_read_size_bytes=max_message_read_size_bytes,
            core_version2tls_versions=core_version2tls_versions,
            federated=federated,
            binary_payload_websocket_only=binary_payload_websocket_only,
            quic_connection_timeout_seconds=quic_connection_timeout_seconds,
            tag=tag,
            sync=sync,
            request_options=request_options,
        )
        return _response.data

    def get_input_metric(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseInputMetric:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInputMetric
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.get_input_metric(
            name="name",
        )
        """
        _response = self._raw_client.get_input_metric(name, request_options=request_options)
        return _response.data

    def deolete_input(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseInput:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInput
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.deolete_input(
            name="name",
        )
        """
        _response = self._raw_client.deolete_input(name, request_options=request_options)
        return _response.data

    def is_store_forward_chat_enabled(self, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.is_store_forward_chat_enabled()
        """
        _response = self._raw_client.is_store_forward_chat_enabled(request_options=request_options)
        return _response.data

    def get_database_cot_counts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submission_api.get_database_cot_counts()
        """
        _response = self._raw_client.get_database_cot_counts(request_options=request_options)
        return _response.data


class AsyncSubmissionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSubmissionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSubmissionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSubmissionApiClient
        """
        return self._raw_client

    async def modify_input(
        self,
        id: str,
        *,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[InputAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseConnectionModifyResult:
        """
        Parameters
        ----------
        id : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[InputAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConnectionModifyResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.modify_input(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_input(
            id,
            filtergroup=filtergroup,
            filter=filter,
            auth=auth,
            auth_required=auth_required,
            name=name,
            protocol=protocol,
            port=port,
            group=group,
            iface=iface,
            archive=archive,
            anongroup=anongroup,
            archive_only=archive_only,
            core_version=core_version,
            sync_cache_retention_seconds=sync_cache_retention_seconds,
            max_message_read_size_bytes=max_message_read_size_bytes,
            core_version2tls_versions=core_version2tls_versions,
            federated=federated,
            binary_payload_websocket_only=binary_payload_websocket_only,
            quic_connection_timeout_seconds=quic_connection_timeout_seconds,
            request_options=request_options,
        )
        return _response.data

    async def enable_store_forward_chat(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.enable_store_forward_chat()


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_store_forward_chat(request_options=request_options)
        return _response.data

    async def disable_store_forward_chat(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.disable_store_forward_chat()


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_store_forward_chat(request_options=request_options)
        return _response.data

    async def get_config_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMessagingConfigInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMessagingConfigInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.get_config_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_info(request_options=request_options)
        return _response.data

    async def modify_config_info(
        self,
        *,
        latest_sa: typing.Optional[bool] = OMIT,
        num_db_connections: typing.Optional[int] = OMIT,
        num_auto_db_connections: typing.Optional[int] = OMIT,
        connection_pool_auto_size: typing.Optional[bool] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        db_username: typing.Optional[str] = OMIT,
        db_password: typing.Optional[str] = OMIT,
        db_url: typing.Optional[str] = OMIT,
        ssl_enabled: typing.Optional[bool] = OMIT,
        ssl_mode: typing.Optional[str] = OMIT,
        ssl_cert: typing.Optional[str] = OMIT,
        ssl_key: typing.Optional[str] = OMIT,
        ssl_root_cert: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        latest_sa : typing.Optional[bool]

        num_db_connections : typing.Optional[int]

        num_auto_db_connections : typing.Optional[int]

        connection_pool_auto_size : typing.Optional[bool]

        archive : typing.Optional[bool]

        db_username : typing.Optional[str]

        db_password : typing.Optional[str]

        db_url : typing.Optional[str]

        ssl_enabled : typing.Optional[bool]

        ssl_mode : typing.Optional[str]

        ssl_cert : typing.Optional[str]

        ssl_key : typing.Optional[str]

        ssl_root_cert : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.modify_config_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_config_info(
            latest_sa=latest_sa,
            num_db_connections=num_db_connections,
            num_auto_db_connections=num_auto_db_connections,
            connection_pool_auto_size=connection_pool_auto_size,
            archive=archive,
            db_username=db_username,
            db_password=db_password,
            db_url=db_url,
            ssl_enabled=ssl_enabled,
            ssl_mode=ssl_mode,
            ssl_cert=ssl_cert,
            ssl_key=ssl_key,
            ssl_root_cert=ssl_root_cert,
            request_options=request_options,
        )
        return _response.data

    async def get_data_feed(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseDataFeed:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.get_data_feed(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_data_feed(name, request_options=request_options)
        return _response.data

    async def modify_data_feed(
        self,
        name_: str,
        *,
        uuid_: str,
        type: str,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[DataFeedAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        tag: typing.Optional[typing.Sequence[str]] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseDataFeed:
        """
        Parameters
        ----------
        name_ : str

        uuid_ : str

        type : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[DataFeedAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        tag : typing.Optional[typing.Sequence[str]]

        sync : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.modify_data_feed(
                name_="name",
                uuid_="uuid",
                type="type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_data_feed(
            name_,
            uuid_=uuid_,
            type=type,
            filtergroup=filtergroup,
            filter=filter,
            auth=auth,
            auth_required=auth_required,
            name=name,
            protocol=protocol,
            port=port,
            group=group,
            iface=iface,
            archive=archive,
            anongroup=anongroup,
            archive_only=archive_only,
            core_version=core_version,
            sync_cache_retention_seconds=sync_cache_retention_seconds,
            max_message_read_size_bytes=max_message_read_size_bytes,
            core_version2tls_versions=core_version2tls_versions,
            federated=federated,
            binary_payload_websocket_only=binary_payload_websocket_only,
            quic_connection_timeout_seconds=quic_connection_timeout_seconds,
            tag=tag,
            sync=sync,
            request_options=request_options,
        )
        return _response.data

    async def delete_data_feed(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseDataFeed:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.delete_data_feed(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_data_feed(name, request_options=request_options)
        return _response.data

    async def get_input_metrics(
        self,
        *,
        exclude_data_feeds: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSortedSetInputMetric:
        """
        Parameters
        ----------
        exclude_data_feeds : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetInputMetric
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.get_input_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_input_metrics(
            exclude_data_feeds=exclude_data_feeds, request_options=request_options
        )
        return _response.data

    async def create_input(
        self,
        *,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[InputAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseInput:
        """
        Parameters
        ----------
        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[InputAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInput
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.create_input()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_input(
            filtergroup=filtergroup,
            filter=filter,
            auth=auth,
            auth_required=auth_required,
            name=name,
            protocol=protocol,
            port=port,
            group=group,
            iface=iface,
            archive=archive,
            anongroup=anongroup,
            archive_only=archive_only,
            core_version=core_version,
            sync_cache_retention_seconds=sync_cache_retention_seconds,
            max_message_read_size_bytes=max_message_read_size_bytes,
            core_version2tls_versions=core_version2tls_versions,
            federated=federated,
            binary_payload_websocket_only=binary_payload_websocket_only,
            quic_connection_timeout_seconds=quic_connection_timeout_seconds,
            request_options=request_options,
        )
        return _response.data

    async def create_data_feed(
        self,
        *,
        uuid_: str,
        type: str,
        filtergroup: typing.Optional[typing.Sequence[str]] = OMIT,
        filter: typing.Optional[Filter] = OMIT,
        auth: typing.Optional[DataFeedAuth] = OMIT,
        auth_required: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        protocol: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        group: typing.Optional[str] = OMIT,
        iface: typing.Optional[str] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        anongroup: typing.Optional[bool] = OMIT,
        archive_only: typing.Optional[bool] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        sync_cache_retention_seconds: typing.Optional[int] = OMIT,
        max_message_read_size_bytes: typing.Optional[int] = OMIT,
        core_version2tls_versions: typing.Optional[str] = OMIT,
        federated: typing.Optional[bool] = OMIT,
        binary_payload_websocket_only: typing.Optional[bool] = OMIT,
        quic_connection_timeout_seconds: typing.Optional[int] = OMIT,
        tag: typing.Optional[typing.Sequence[str]] = OMIT,
        sync: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseDataFeed:
        """
        Parameters
        ----------
        uuid_ : str

        type : str

        filtergroup : typing.Optional[typing.Sequence[str]]

        filter : typing.Optional[Filter]

        auth : typing.Optional[DataFeedAuth]

        auth_required : typing.Optional[bool]

        name : typing.Optional[str]

        protocol : typing.Optional[str]

        port : typing.Optional[int]

        group : typing.Optional[str]

        iface : typing.Optional[str]

        archive : typing.Optional[bool]

        anongroup : typing.Optional[bool]

        archive_only : typing.Optional[bool]

        core_version : typing.Optional[int]

        sync_cache_retention_seconds : typing.Optional[int]

        max_message_read_size_bytes : typing.Optional[int]

        core_version2tls_versions : typing.Optional[str]

        federated : typing.Optional[bool]

        binary_payload_websocket_only : typing.Optional[bool]

        quic_connection_timeout_seconds : typing.Optional[int]

        tag : typing.Optional[typing.Sequence[str]]

        sync : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseDataFeed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.create_data_feed(
                uuid_="uuid",
                type="type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_data_feed(
            uuid_=uuid_,
            type=type,
            filtergroup=filtergroup,
            filter=filter,
            auth=auth,
            auth_required=auth_required,
            name=name,
            protocol=protocol,
            port=port,
            group=group,
            iface=iface,
            archive=archive,
            anongroup=anongroup,
            archive_only=archive_only,
            core_version=core_version,
            sync_cache_retention_seconds=sync_cache_retention_seconds,
            max_message_read_size_bytes=max_message_read_size_bytes,
            core_version2tls_versions=core_version2tls_versions,
            federated=federated,
            binary_payload_websocket_only=binary_payload_websocket_only,
            quic_connection_timeout_seconds=quic_connection_timeout_seconds,
            tag=tag,
            sync=sync,
            request_options=request_options,
        )
        return _response.data

    async def get_input_metric(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseInputMetric:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInputMetric
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.get_input_metric(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_input_metric(name, request_options=request_options)
        return _response.data

    async def deolete_input(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseInput:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInput
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.deolete_input(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deolete_input(name, request_options=request_options)
        return _response.data

    async def is_store_forward_chat_enabled(self, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.is_store_forward_chat_enabled()


        asyncio.run(main())
        """
        _response = await self._raw_client.is_store_forward_chat_enabled(request_options=request_options)
        return _response.data

    async def get_database_cot_counts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.submission_api.get_database_cot_counts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_database_cot_counts(request_options=request_options)
        return _response.data
