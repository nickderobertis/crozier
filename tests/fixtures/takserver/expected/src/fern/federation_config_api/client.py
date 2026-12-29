

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_boolean import ApiResponseBoolean
from ..types.api_response_federation_config_info import ApiResponseFederationConfigInfo
from ..types.api_response_string import ApiResponseString
from ..types.federation_port import FederationPort
from ..types.mission import Mission
from ..types.v1tls import V1Tls
from .raw_client import AsyncRawFederationConfigApiClient, RawFederationConfigApiClient


OMIT = typing.cast(typing.Any, ...)


class FederationConfigApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFederationConfigApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFederationConfigApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFederationConfigApiClient
        """
        return self._raw_client

    def get_federation_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseFederationConfigInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseFederationConfigInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_config_api.get_federation_config()
        """
        _response = self._raw_client.get_federation_config(request_options=request_options)
        return _response.data

    def modify_federation_config(
        self,
        *,
        server_port_enabled: typing.Optional[bool] = OMIT,
        server_portv1: typing.Optional[int] = OMIT,
        server_portv2: typing.Optional[int] = OMIT,
        server_port_enabledv2: typing.Optional[bool] = OMIT,
        truststore_path: typing.Optional[str] = OMIT,
        truststore_pass: typing.Optional[str] = OMIT,
        tls_version: typing.Optional[str] = OMIT,
        web_base_url: typing.Optional[str] = OMIT,
        allow_mission_federation: typing.Optional[bool] = OMIT,
        allow_data_feed_federation: typing.Optional[bool] = OMIT,
        allow_federated_delete: typing.Optional[bool] = OMIT,
        enable_mission_federation_disruption_tolerance: typing.Optional[bool] = OMIT,
        mission_federation_disruption_tolerance_recency_seconds: typing.Optional[int] = OMIT,
        mission_interval: typing.Optional[typing.Sequence[Mission]] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        v1ports: typing.Optional[typing.Sequence[FederationPort]] = OMIT,
        v1tls: typing.Optional[typing.Sequence[V1Tls]] = OMIT,
        enable_data_package_and_mission_file_filter: typing.Optional[bool] = OMIT,
        file_extension: typing.Optional[typing.Sequence[str]] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        enable_mission_federation_file_filter: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        server_port_enabled : typing.Optional[bool]

        server_portv1 : typing.Optional[int]

        server_portv2 : typing.Optional[int]

        server_port_enabledv2 : typing.Optional[bool]

        truststore_path : typing.Optional[str]

        truststore_pass : typing.Optional[str]

        tls_version : typing.Optional[str]

        web_base_url : typing.Optional[str]

        allow_mission_federation : typing.Optional[bool]

        allow_data_feed_federation : typing.Optional[bool]

        allow_federated_delete : typing.Optional[bool]

        enable_mission_federation_disruption_tolerance : typing.Optional[bool]

        mission_federation_disruption_tolerance_recency_seconds : typing.Optional[int]

        mission_interval : typing.Optional[typing.Sequence[Mission]]

        core_version : typing.Optional[int]

        v1ports : typing.Optional[typing.Sequence[FederationPort]]

        v1tls : typing.Optional[typing.Sequence[V1Tls]]

        enable_data_package_and_mission_file_filter : typing.Optional[bool]

        file_extension : typing.Optional[typing.Sequence[str]]

        enabled : typing.Optional[bool]

        enable_mission_federation_file_filter : typing.Optional[bool]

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
        client.federation_config_api.modify_federation_config()
        """
        _response = self._raw_client.modify_federation_config(
            server_port_enabled=server_port_enabled,
            server_portv1=server_portv1,
            server_portv2=server_portv2,
            server_port_enabledv2=server_port_enabledv2,
            truststore_path=truststore_path,
            truststore_pass=truststore_pass,
            tls_version=tls_version,
            web_base_url=web_base_url,
            allow_mission_federation=allow_mission_federation,
            allow_data_feed_federation=allow_data_feed_federation,
            allow_federated_delete=allow_federated_delete,
            enable_mission_federation_disruption_tolerance=enable_mission_federation_disruption_tolerance,
            mission_federation_disruption_tolerance_recency_seconds=mission_federation_disruption_tolerance_recency_seconds,
            mission_interval=mission_interval,
            core_version=core_version,
            v1ports=v1ports,
            v1tls=v1tls,
            enable_data_package_and_mission_file_filter=enable_data_package_and_mission_file_filter,
            file_extension=file_extension,
            enabled=enabled,
            enable_mission_federation_file_filter=enable_mission_federation_file_filter,
            request_options=request_options,
        )
        return _response.data

    def verify_federation_truststore(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_config_api.verify_federation_truststore()
        """
        _response = self._raw_client.verify_federation_truststore(request_options=request_options)
        return _response.data


class AsyncFederationConfigApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFederationConfigApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFederationConfigApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFederationConfigApiClient
        """
        return self._raw_client

    async def get_federation_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseFederationConfigInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseFederationConfigInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_config_api.get_federation_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federation_config(request_options=request_options)
        return _response.data

    async def modify_federation_config(
        self,
        *,
        server_port_enabled: typing.Optional[bool] = OMIT,
        server_portv1: typing.Optional[int] = OMIT,
        server_portv2: typing.Optional[int] = OMIT,
        server_port_enabledv2: typing.Optional[bool] = OMIT,
        truststore_path: typing.Optional[str] = OMIT,
        truststore_pass: typing.Optional[str] = OMIT,
        tls_version: typing.Optional[str] = OMIT,
        web_base_url: typing.Optional[str] = OMIT,
        allow_mission_federation: typing.Optional[bool] = OMIT,
        allow_data_feed_federation: typing.Optional[bool] = OMIT,
        allow_federated_delete: typing.Optional[bool] = OMIT,
        enable_mission_federation_disruption_tolerance: typing.Optional[bool] = OMIT,
        mission_federation_disruption_tolerance_recency_seconds: typing.Optional[int] = OMIT,
        mission_interval: typing.Optional[typing.Sequence[Mission]] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        v1ports: typing.Optional[typing.Sequence[FederationPort]] = OMIT,
        v1tls: typing.Optional[typing.Sequence[V1Tls]] = OMIT,
        enable_data_package_and_mission_file_filter: typing.Optional[bool] = OMIT,
        file_extension: typing.Optional[typing.Sequence[str]] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        enable_mission_federation_file_filter: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        server_port_enabled : typing.Optional[bool]

        server_portv1 : typing.Optional[int]

        server_portv2 : typing.Optional[int]

        server_port_enabledv2 : typing.Optional[bool]

        truststore_path : typing.Optional[str]

        truststore_pass : typing.Optional[str]

        tls_version : typing.Optional[str]

        web_base_url : typing.Optional[str]

        allow_mission_federation : typing.Optional[bool]

        allow_data_feed_federation : typing.Optional[bool]

        allow_federated_delete : typing.Optional[bool]

        enable_mission_federation_disruption_tolerance : typing.Optional[bool]

        mission_federation_disruption_tolerance_recency_seconds : typing.Optional[int]

        mission_interval : typing.Optional[typing.Sequence[Mission]]

        core_version : typing.Optional[int]

        v1ports : typing.Optional[typing.Sequence[FederationPort]]

        v1tls : typing.Optional[typing.Sequence[V1Tls]]

        enable_data_package_and_mission_file_filter : typing.Optional[bool]

        file_extension : typing.Optional[typing.Sequence[str]]

        enabled : typing.Optional[bool]

        enable_mission_federation_file_filter : typing.Optional[bool]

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
            await client.federation_config_api.modify_federation_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_federation_config(
            server_port_enabled=server_port_enabled,
            server_portv1=server_portv1,
            server_portv2=server_portv2,
            server_port_enabledv2=server_port_enabledv2,
            truststore_path=truststore_path,
            truststore_pass=truststore_pass,
            tls_version=tls_version,
            web_base_url=web_base_url,
            allow_mission_federation=allow_mission_federation,
            allow_data_feed_federation=allow_data_feed_federation,
            allow_federated_delete=allow_federated_delete,
            enable_mission_federation_disruption_tolerance=enable_mission_federation_disruption_tolerance,
            mission_federation_disruption_tolerance_recency_seconds=mission_federation_disruption_tolerance_recency_seconds,
            mission_interval=mission_interval,
            core_version=core_version,
            v1ports=v1ports,
            v1tls=v1tls,
            enable_data_package_and_mission_file_filter=enable_data_package_and_mission_file_filter,
            file_extension=file_extension,
            enabled=enabled,
            enable_mission_federation_file_filter=enable_mission_federation_file_filter,
            request_options=request_options,
        )
        return _response.data

    async def verify_federation_truststore(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_config_api.verify_federation_truststore()


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_federation_truststore(request_options=request_options)
        return _response.data
