

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.hal_info import HalInfo
from ..types.io_fog_node_info_response import IoFogNodeInfoResponse
from ..types.io_fog_nodes_list_response import IoFogNodesListResponse
from ..types.new_io_fog_node_response import NewIoFogNodeResponse
from ..types.provisioning_key_response import ProvisioningKeyResponse
from ..types.update_io_fog_node_request_body_nats_mode import UpdateIoFogNodeRequestBodyNatsMode
from ..types.update_io_fog_node_request_body_router_mode import UpdateIoFogNodeRequestBodyRouterMode
from .raw_client import AsyncRawIoFogClient, RawIoFogClient
from .types.set_version_command_request_version_command import SetVersionCommandRequestVersionCommand


OMIT = typing.cast(typing.Any, ...)


class IoFogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIoFogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIoFogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIoFogClient
        """
        return self._raw_client

    def get_io_fog_nodes(self, *, request_options: typing.Optional[RequestOptions] = None) -> IoFogNodesListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IoFogNodesListResponse
            List of ioFog nodes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.io_fog.get_io_fog_nodes()
        """
        _response = self._raw_client.get_io_fog_nodes(request_options=request_options)
        return _response.data

    def create_io_fog_node(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        description: typing.Optional[str] = OMIT,
        docker_url: typing.Optional[str] = OMIT,
        container_engine: typing.Optional[str] = OMIT,
        deployment_type: typing.Optional[str] = OMIT,
        disk_limit: typing.Optional[float] = OMIT,
        disk_directory: typing.Optional[str] = OMIT,
        memory_limit: typing.Optional[float] = OMIT,
        cpu_limit: typing.Optional[float] = OMIT,
        log_limit: typing.Optional[float] = OMIT,
        log_directory: typing.Optional[str] = OMIT,
        log_file_count: typing.Optional[float] = OMIT,
        status_frequency: typing.Optional[float] = OMIT,
        change_frequency: typing.Optional[float] = OMIT,
        device_scan_frequency: typing.Optional[float] = OMIT,
        bluetooth_enabled: typing.Optional[bool] = OMIT,
        watchdog_enabled: typing.Optional[bool] = OMIT,
        abstracted_hardware_enabled: typing.Optional[bool] = OMIT,
        fog_type: typing.Optional[float] = OMIT,
        docker_pruning_frequency: typing.Optional[float] = OMIT,
        available_disk_threshold: typing.Optional[float] = OMIT,
        log_level: typing.Optional[str] = OMIT,
        is_system: typing.Optional[bool] = OMIT,
        router_mode: typing.Optional[UpdateIoFogNodeRequestBodyRouterMode] = OMIT,
        messaging_port: typing.Optional[float] = OMIT,
        inter_router_port: typing.Optional[float] = OMIT,
        edge_router_port: typing.Optional[float] = OMIT,
        nats_mode: typing.Optional[UpdateIoFogNodeRequestBodyNatsMode] = OMIT,
        nats_server_port: typing.Optional[float] = OMIT,
        nats_leaf_port: typing.Optional[float] = OMIT,
        nats_cluster_port: typing.Optional[float] = OMIT,
        nats_mqtt_port: typing.Optional[float] = OMIT,
        nats_http_port: typing.Optional[float] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        upstream_nats_servers: typing.Optional[typing.Sequence[str]] = OMIT,
        host: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        upstream_routers: typing.Optional[typing.Sequence[str]] = OMIT,
        network_router: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NewIoFogNodeResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        location : typing.Optional[str]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        description : typing.Optional[str]

        docker_url : typing.Optional[str]

        container_engine : typing.Optional[str]

        deployment_type : typing.Optional[str]

        disk_limit : typing.Optional[float]

        disk_directory : typing.Optional[str]

        memory_limit : typing.Optional[float]

        cpu_limit : typing.Optional[float]

        log_limit : typing.Optional[float]

        log_directory : typing.Optional[str]

        log_file_count : typing.Optional[float]

        status_frequency : typing.Optional[float]

        change_frequency : typing.Optional[float]

        device_scan_frequency : typing.Optional[float]

        bluetooth_enabled : typing.Optional[bool]

        watchdog_enabled : typing.Optional[bool]

        abstracted_hardware_enabled : typing.Optional[bool]

        fog_type : typing.Optional[float]

        docker_pruning_frequency : typing.Optional[float]

        available_disk_threshold : typing.Optional[float]

        log_level : typing.Optional[str]

        is_system : typing.Optional[bool]

        router_mode : typing.Optional[UpdateIoFogNodeRequestBodyRouterMode]

        messaging_port : typing.Optional[float]

        inter_router_port : typing.Optional[float]

        edge_router_port : typing.Optional[float]

        nats_mode : typing.Optional[UpdateIoFogNodeRequestBodyNatsMode]

        nats_server_port : typing.Optional[float]

        nats_leaf_port : typing.Optional[float]

        nats_cluster_port : typing.Optional[float]

        nats_mqtt_port : typing.Optional[float]

        nats_http_port : typing.Optional[float]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        upstream_nats_servers : typing.Optional[typing.Sequence[str]]

        host : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        upstream_routers : typing.Optional[typing.Sequence[str]]

        network_router : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewIoFogNodeResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.io_fog.create_io_fog_node()
        """
        _response = self._raw_client.create_io_fog_node(
            name=name,
            location=location,
            latitude=latitude,
            longitude=longitude,
            description=description,
            docker_url=docker_url,
            container_engine=container_engine,
            deployment_type=deployment_type,
            disk_limit=disk_limit,
            disk_directory=disk_directory,
            memory_limit=memory_limit,
            cpu_limit=cpu_limit,
            log_limit=log_limit,
            log_directory=log_directory,
            log_file_count=log_file_count,
            status_frequency=status_frequency,
            change_frequency=change_frequency,
            device_scan_frequency=device_scan_frequency,
            bluetooth_enabled=bluetooth_enabled,
            watchdog_enabled=watchdog_enabled,
            abstracted_hardware_enabled=abstracted_hardware_enabled,
            fog_type=fog_type,
            docker_pruning_frequency=docker_pruning_frequency,
            available_disk_threshold=available_disk_threshold,
            log_level=log_level,
            is_system=is_system,
            router_mode=router_mode,
            messaging_port=messaging_port,
            inter_router_port=inter_router_port,
            edge_router_port=edge_router_port,
            nats_mode=nats_mode,
            nats_server_port=nats_server_port,
            nats_leaf_port=nats_leaf_port,
            nats_cluster_port=nats_cluster_port,
            nats_mqtt_port=nats_mqtt_port,
            nats_http_port=nats_http_port,
            js_storage_size=js_storage_size,
            js_memory_store_size=js_memory_store_size,
            upstream_nats_servers=upstream_nats_servers,
            host=host,
            tags=tags,
            upstream_routers=upstream_routers,
            network_router=network_router,
            request_options=request_options,
        )
        return _response.data

    def get_io_fog_node(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IoFogNodeInfoResponse:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IoFogNodeInfoResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.io_fog.get_io_fog_node(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_io_fog_node(uuid_, request_options=request_options)
        return _response.data

    def delete_io_fog_node(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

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
        )
        client.io_fog.delete_io_fog_node(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.delete_io_fog_node(uuid_, request_options=request_options)
        return _response.data

    def update_io_fog_node(
        self,
        uuid_: str,
        *,
        name: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        description: typing.Optional[str] = OMIT,
        docker_url: typing.Optional[str] = OMIT,
        container_engine: typing.Optional[str] = OMIT,
        deployment_type: typing.Optional[str] = OMIT,
        disk_limit: typing.Optional[float] = OMIT,
        disk_directory: typing.Optional[str] = OMIT,
        memory_limit: typing.Optional[float] = OMIT,
        cpu_limit: typing.Optional[float] = OMIT,
        log_limit: typing.Optional[float] = OMIT,
        log_directory: typing.Optional[str] = OMIT,
        log_file_count: typing.Optional[float] = OMIT,
        status_frequency: typing.Optional[float] = OMIT,
        change_frequency: typing.Optional[float] = OMIT,
        device_scan_frequency: typing.Optional[float] = OMIT,
        bluetooth_enabled: typing.Optional[bool] = OMIT,
        watchdog_enabled: typing.Optional[bool] = OMIT,
        abstracted_hardware_enabled: typing.Optional[bool] = OMIT,
        fog_type: typing.Optional[float] = OMIT,
        docker_pruning_frequency: typing.Optional[float] = OMIT,
        available_disk_threshold: typing.Optional[float] = OMIT,
        log_level: typing.Optional[str] = OMIT,
        is_system: typing.Optional[bool] = OMIT,
        router_mode: typing.Optional[UpdateIoFogNodeRequestBodyRouterMode] = OMIT,
        messaging_port: typing.Optional[float] = OMIT,
        inter_router_port: typing.Optional[float] = OMIT,
        edge_router_port: typing.Optional[float] = OMIT,
        nats_mode: typing.Optional[UpdateIoFogNodeRequestBodyNatsMode] = OMIT,
        nats_server_port: typing.Optional[float] = OMIT,
        nats_leaf_port: typing.Optional[float] = OMIT,
        nats_cluster_port: typing.Optional[float] = OMIT,
        nats_mqtt_port: typing.Optional[float] = OMIT,
        nats_http_port: typing.Optional[float] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        upstream_nats_servers: typing.Optional[typing.Sequence[str]] = OMIT,
        host: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        upstream_routers: typing.Optional[typing.Sequence[str]] = OMIT,
        network_router: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        name : typing.Optional[str]

        location : typing.Optional[str]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        description : typing.Optional[str]

        docker_url : typing.Optional[str]

        container_engine : typing.Optional[str]

        deployment_type : typing.Optional[str]

        disk_limit : typing.Optional[float]

        disk_directory : typing.Optional[str]

        memory_limit : typing.Optional[float]

        cpu_limit : typing.Optional[float]

        log_limit : typing.Optional[float]

        log_directory : typing.Optional[str]

        log_file_count : typing.Optional[float]

        status_frequency : typing.Optional[float]

        change_frequency : typing.Optional[float]

        device_scan_frequency : typing.Optional[float]

        bluetooth_enabled : typing.Optional[bool]

        watchdog_enabled : typing.Optional[bool]

        abstracted_hardware_enabled : typing.Optional[bool]

        fog_type : typing.Optional[float]

        docker_pruning_frequency : typing.Optional[float]

        available_disk_threshold : typing.Optional[float]

        log_level : typing.Optional[str]

        is_system : typing.Optional[bool]

        router_mode : typing.Optional[UpdateIoFogNodeRequestBodyRouterMode]

        messaging_port : typing.Optional[float]

        inter_router_port : typing.Optional[float]

        edge_router_port : typing.Optional[float]

        nats_mode : typing.Optional[UpdateIoFogNodeRequestBodyNatsMode]

        nats_server_port : typing.Optional[float]

        nats_leaf_port : typing.Optional[float]

        nats_cluster_port : typing.Optional[float]

        nats_mqtt_port : typing.Optional[float]

        nats_http_port : typing.Optional[float]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        upstream_nats_servers : typing.Optional[typing.Sequence[str]]

        host : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        upstream_routers : typing.Optional[typing.Sequence[str]]

        network_router : typing.Optional[str]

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
        )
        client.io_fog.update_io_fog_node(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.update_io_fog_node(
            uuid_,
            name=name,
            location=location,
            latitude=latitude,
            longitude=longitude,
            description=description,
            docker_url=docker_url,
            container_engine=container_engine,
            deployment_type=deployment_type,
            disk_limit=disk_limit,
            disk_directory=disk_directory,
            memory_limit=memory_limit,
            cpu_limit=cpu_limit,
            log_limit=log_limit,
            log_directory=log_directory,
            log_file_count=log_file_count,
            status_frequency=status_frequency,
            change_frequency=change_frequency,
            device_scan_frequency=device_scan_frequency,
            bluetooth_enabled=bluetooth_enabled,
            watchdog_enabled=watchdog_enabled,
            abstracted_hardware_enabled=abstracted_hardware_enabled,
            fog_type=fog_type,
            docker_pruning_frequency=docker_pruning_frequency,
            available_disk_threshold=available_disk_threshold,
            log_level=log_level,
            is_system=is_system,
            router_mode=router_mode,
            messaging_port=messaging_port,
            inter_router_port=inter_router_port,
            edge_router_port=edge_router_port,
            nats_mode=nats_mode,
            nats_server_port=nats_server_port,
            nats_leaf_port=nats_leaf_port,
            nats_cluster_port=nats_cluster_port,
            nats_mqtt_port=nats_mqtt_port,
            nats_http_port=nats_http_port,
            js_storage_size=js_storage_size,
            js_memory_store_size=js_memory_store_size,
            upstream_nats_servers=upstream_nats_servers,
            host=host,
            tags=tags,
            upstream_routers=upstream_routers,
            network_router=network_router,
            request_options=request_options,
        )
        return _response.data

    def generate_provisioning_key(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProvisioningKeyResponse:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProvisioningKeyResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.io_fog.generate_provisioning_key(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.generate_provisioning_key(uuid_, request_options=request_options)
        return _response.data

    def set_version_command(
        self,
        uuid_: str,
        version_command: SetVersionCommandRequestVersionCommand,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        version_command : SetVersionCommandRequestVersionCommand
            change version command

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.io_fog import SetVersionCommandRequestVersionCommand

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.io_fog.set_version_command(
            uuid_="uuid",
            version_command=SetVersionCommandRequestVersionCommand.UPGRADE,
        )
        """
        _response = self._raw_client.set_version_command(uuid_, version_command, request_options=request_options)
        return _response.data

    def set_reboot_command(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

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
        )
        client.io_fog.set_reboot_command(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.set_reboot_command(uuid_, request_options=request_options)
        return _response.data

    def set_prune_command(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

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
        )
        client.io_fog.set_prune_command(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.set_prune_command(uuid_, request_options=request_options)
        return _response.data

    def get_fog_hal_hardware_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HalInfo:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HalInfo
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.io_fog.get_fog_hal_hardware_info(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_fog_hal_hardware_info(uuid_, request_options=request_options)
        return _response.data

    def get_fog_hal_usb_info(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> HalInfo:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HalInfo
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.io_fog.get_fog_hal_usb_info(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_fog_hal_usb_info(uuid_, request_options=request_options)
        return _response.data


class AsyncIoFogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIoFogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIoFogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIoFogClient
        """
        return self._raw_client

    async def get_io_fog_nodes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IoFogNodesListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IoFogNodesListResponse
            List of ioFog nodes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.io_fog.get_io_fog_nodes()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_io_fog_nodes(request_options=request_options)
        return _response.data

    async def create_io_fog_node(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        description: typing.Optional[str] = OMIT,
        docker_url: typing.Optional[str] = OMIT,
        container_engine: typing.Optional[str] = OMIT,
        deployment_type: typing.Optional[str] = OMIT,
        disk_limit: typing.Optional[float] = OMIT,
        disk_directory: typing.Optional[str] = OMIT,
        memory_limit: typing.Optional[float] = OMIT,
        cpu_limit: typing.Optional[float] = OMIT,
        log_limit: typing.Optional[float] = OMIT,
        log_directory: typing.Optional[str] = OMIT,
        log_file_count: typing.Optional[float] = OMIT,
        status_frequency: typing.Optional[float] = OMIT,
        change_frequency: typing.Optional[float] = OMIT,
        device_scan_frequency: typing.Optional[float] = OMIT,
        bluetooth_enabled: typing.Optional[bool] = OMIT,
        watchdog_enabled: typing.Optional[bool] = OMIT,
        abstracted_hardware_enabled: typing.Optional[bool] = OMIT,
        fog_type: typing.Optional[float] = OMIT,
        docker_pruning_frequency: typing.Optional[float] = OMIT,
        available_disk_threshold: typing.Optional[float] = OMIT,
        log_level: typing.Optional[str] = OMIT,
        is_system: typing.Optional[bool] = OMIT,
        router_mode: typing.Optional[UpdateIoFogNodeRequestBodyRouterMode] = OMIT,
        messaging_port: typing.Optional[float] = OMIT,
        inter_router_port: typing.Optional[float] = OMIT,
        edge_router_port: typing.Optional[float] = OMIT,
        nats_mode: typing.Optional[UpdateIoFogNodeRequestBodyNatsMode] = OMIT,
        nats_server_port: typing.Optional[float] = OMIT,
        nats_leaf_port: typing.Optional[float] = OMIT,
        nats_cluster_port: typing.Optional[float] = OMIT,
        nats_mqtt_port: typing.Optional[float] = OMIT,
        nats_http_port: typing.Optional[float] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        upstream_nats_servers: typing.Optional[typing.Sequence[str]] = OMIT,
        host: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        upstream_routers: typing.Optional[typing.Sequence[str]] = OMIT,
        network_router: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NewIoFogNodeResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        location : typing.Optional[str]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        description : typing.Optional[str]

        docker_url : typing.Optional[str]

        container_engine : typing.Optional[str]

        deployment_type : typing.Optional[str]

        disk_limit : typing.Optional[float]

        disk_directory : typing.Optional[str]

        memory_limit : typing.Optional[float]

        cpu_limit : typing.Optional[float]

        log_limit : typing.Optional[float]

        log_directory : typing.Optional[str]

        log_file_count : typing.Optional[float]

        status_frequency : typing.Optional[float]

        change_frequency : typing.Optional[float]

        device_scan_frequency : typing.Optional[float]

        bluetooth_enabled : typing.Optional[bool]

        watchdog_enabled : typing.Optional[bool]

        abstracted_hardware_enabled : typing.Optional[bool]

        fog_type : typing.Optional[float]

        docker_pruning_frequency : typing.Optional[float]

        available_disk_threshold : typing.Optional[float]

        log_level : typing.Optional[str]

        is_system : typing.Optional[bool]

        router_mode : typing.Optional[UpdateIoFogNodeRequestBodyRouterMode]

        messaging_port : typing.Optional[float]

        inter_router_port : typing.Optional[float]

        edge_router_port : typing.Optional[float]

        nats_mode : typing.Optional[UpdateIoFogNodeRequestBodyNatsMode]

        nats_server_port : typing.Optional[float]

        nats_leaf_port : typing.Optional[float]

        nats_cluster_port : typing.Optional[float]

        nats_mqtt_port : typing.Optional[float]

        nats_http_port : typing.Optional[float]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        upstream_nats_servers : typing.Optional[typing.Sequence[str]]

        host : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        upstream_routers : typing.Optional[typing.Sequence[str]]

        network_router : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewIoFogNodeResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.io_fog.create_io_fog_node()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_io_fog_node(
            name=name,
            location=location,
            latitude=latitude,
            longitude=longitude,
            description=description,
            docker_url=docker_url,
            container_engine=container_engine,
            deployment_type=deployment_type,
            disk_limit=disk_limit,
            disk_directory=disk_directory,
            memory_limit=memory_limit,
            cpu_limit=cpu_limit,
            log_limit=log_limit,
            log_directory=log_directory,
            log_file_count=log_file_count,
            status_frequency=status_frequency,
            change_frequency=change_frequency,
            device_scan_frequency=device_scan_frequency,
            bluetooth_enabled=bluetooth_enabled,
            watchdog_enabled=watchdog_enabled,
            abstracted_hardware_enabled=abstracted_hardware_enabled,
            fog_type=fog_type,
            docker_pruning_frequency=docker_pruning_frequency,
            available_disk_threshold=available_disk_threshold,
            log_level=log_level,
            is_system=is_system,
            router_mode=router_mode,
            messaging_port=messaging_port,
            inter_router_port=inter_router_port,
            edge_router_port=edge_router_port,
            nats_mode=nats_mode,
            nats_server_port=nats_server_port,
            nats_leaf_port=nats_leaf_port,
            nats_cluster_port=nats_cluster_port,
            nats_mqtt_port=nats_mqtt_port,
            nats_http_port=nats_http_port,
            js_storage_size=js_storage_size,
            js_memory_store_size=js_memory_store_size,
            upstream_nats_servers=upstream_nats_servers,
            host=host,
            tags=tags,
            upstream_routers=upstream_routers,
            network_router=network_router,
            request_options=request_options,
        )
        return _response.data

    async def get_io_fog_node(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IoFogNodeInfoResponse:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IoFogNodeInfoResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.io_fog.get_io_fog_node(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_io_fog_node(uuid_, request_options=request_options)
        return _response.data

    async def delete_io_fog_node(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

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
        )


        async def main() -> None:
            await client.io_fog.delete_io_fog_node(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_io_fog_node(uuid_, request_options=request_options)
        return _response.data

    async def update_io_fog_node(
        self,
        uuid_: str,
        *,
        name: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        description: typing.Optional[str] = OMIT,
        docker_url: typing.Optional[str] = OMIT,
        container_engine: typing.Optional[str] = OMIT,
        deployment_type: typing.Optional[str] = OMIT,
        disk_limit: typing.Optional[float] = OMIT,
        disk_directory: typing.Optional[str] = OMIT,
        memory_limit: typing.Optional[float] = OMIT,
        cpu_limit: typing.Optional[float] = OMIT,
        log_limit: typing.Optional[float] = OMIT,
        log_directory: typing.Optional[str] = OMIT,
        log_file_count: typing.Optional[float] = OMIT,
        status_frequency: typing.Optional[float] = OMIT,
        change_frequency: typing.Optional[float] = OMIT,
        device_scan_frequency: typing.Optional[float] = OMIT,
        bluetooth_enabled: typing.Optional[bool] = OMIT,
        watchdog_enabled: typing.Optional[bool] = OMIT,
        abstracted_hardware_enabled: typing.Optional[bool] = OMIT,
        fog_type: typing.Optional[float] = OMIT,
        docker_pruning_frequency: typing.Optional[float] = OMIT,
        available_disk_threshold: typing.Optional[float] = OMIT,
        log_level: typing.Optional[str] = OMIT,
        is_system: typing.Optional[bool] = OMIT,
        router_mode: typing.Optional[UpdateIoFogNodeRequestBodyRouterMode] = OMIT,
        messaging_port: typing.Optional[float] = OMIT,
        inter_router_port: typing.Optional[float] = OMIT,
        edge_router_port: typing.Optional[float] = OMIT,
        nats_mode: typing.Optional[UpdateIoFogNodeRequestBodyNatsMode] = OMIT,
        nats_server_port: typing.Optional[float] = OMIT,
        nats_leaf_port: typing.Optional[float] = OMIT,
        nats_cluster_port: typing.Optional[float] = OMIT,
        nats_mqtt_port: typing.Optional[float] = OMIT,
        nats_http_port: typing.Optional[float] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        upstream_nats_servers: typing.Optional[typing.Sequence[str]] = OMIT,
        host: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        upstream_routers: typing.Optional[typing.Sequence[str]] = OMIT,
        network_router: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        name : typing.Optional[str]

        location : typing.Optional[str]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        description : typing.Optional[str]

        docker_url : typing.Optional[str]

        container_engine : typing.Optional[str]

        deployment_type : typing.Optional[str]

        disk_limit : typing.Optional[float]

        disk_directory : typing.Optional[str]

        memory_limit : typing.Optional[float]

        cpu_limit : typing.Optional[float]

        log_limit : typing.Optional[float]

        log_directory : typing.Optional[str]

        log_file_count : typing.Optional[float]

        status_frequency : typing.Optional[float]

        change_frequency : typing.Optional[float]

        device_scan_frequency : typing.Optional[float]

        bluetooth_enabled : typing.Optional[bool]

        watchdog_enabled : typing.Optional[bool]

        abstracted_hardware_enabled : typing.Optional[bool]

        fog_type : typing.Optional[float]

        docker_pruning_frequency : typing.Optional[float]

        available_disk_threshold : typing.Optional[float]

        log_level : typing.Optional[str]

        is_system : typing.Optional[bool]

        router_mode : typing.Optional[UpdateIoFogNodeRequestBodyRouterMode]

        messaging_port : typing.Optional[float]

        inter_router_port : typing.Optional[float]

        edge_router_port : typing.Optional[float]

        nats_mode : typing.Optional[UpdateIoFogNodeRequestBodyNatsMode]

        nats_server_port : typing.Optional[float]

        nats_leaf_port : typing.Optional[float]

        nats_cluster_port : typing.Optional[float]

        nats_mqtt_port : typing.Optional[float]

        nats_http_port : typing.Optional[float]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        upstream_nats_servers : typing.Optional[typing.Sequence[str]]

        host : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        upstream_routers : typing.Optional[typing.Sequence[str]]

        network_router : typing.Optional[str]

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
        )


        async def main() -> None:
            await client.io_fog.update_io_fog_node(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_io_fog_node(
            uuid_,
            name=name,
            location=location,
            latitude=latitude,
            longitude=longitude,
            description=description,
            docker_url=docker_url,
            container_engine=container_engine,
            deployment_type=deployment_type,
            disk_limit=disk_limit,
            disk_directory=disk_directory,
            memory_limit=memory_limit,
            cpu_limit=cpu_limit,
            log_limit=log_limit,
            log_directory=log_directory,
            log_file_count=log_file_count,
            status_frequency=status_frequency,
            change_frequency=change_frequency,
            device_scan_frequency=device_scan_frequency,
            bluetooth_enabled=bluetooth_enabled,
            watchdog_enabled=watchdog_enabled,
            abstracted_hardware_enabled=abstracted_hardware_enabled,
            fog_type=fog_type,
            docker_pruning_frequency=docker_pruning_frequency,
            available_disk_threshold=available_disk_threshold,
            log_level=log_level,
            is_system=is_system,
            router_mode=router_mode,
            messaging_port=messaging_port,
            inter_router_port=inter_router_port,
            edge_router_port=edge_router_port,
            nats_mode=nats_mode,
            nats_server_port=nats_server_port,
            nats_leaf_port=nats_leaf_port,
            nats_cluster_port=nats_cluster_port,
            nats_mqtt_port=nats_mqtt_port,
            nats_http_port=nats_http_port,
            js_storage_size=js_storage_size,
            js_memory_store_size=js_memory_store_size,
            upstream_nats_servers=upstream_nats_servers,
            host=host,
            tags=tags,
            upstream_routers=upstream_routers,
            network_router=network_router,
            request_options=request_options,
        )
        return _response.data

    async def generate_provisioning_key(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProvisioningKeyResponse:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProvisioningKeyResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.io_fog.generate_provisioning_key(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_provisioning_key(uuid_, request_options=request_options)
        return _response.data

    async def set_version_command(
        self,
        uuid_: str,
        version_command: SetVersionCommandRequestVersionCommand,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        version_command : SetVersionCommandRequestVersionCommand
            change version command

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.io_fog import SetVersionCommandRequestVersionCommand

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.io_fog.set_version_command(
                uuid_="uuid",
                version_command=SetVersionCommandRequestVersionCommand.UPGRADE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_version_command(uuid_, version_command, request_options=request_options)
        return _response.data

    async def set_reboot_command(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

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
        )


        async def main() -> None:
            await client.io_fog.set_reboot_command(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_reboot_command(uuid_, request_options=request_options)
        return _response.data

    async def set_prune_command(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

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
        )


        async def main() -> None:
            await client.io_fog.set_prune_command(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_prune_command(uuid_, request_options=request_options)
        return _response.data

    async def get_fog_hal_hardware_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HalInfo:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HalInfo
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.io_fog.get_fog_hal_hardware_info(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fog_hal_hardware_info(uuid_, request_options=request_options)
        return _response.data

    async def get_fog_hal_usb_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HalInfo:
        """
        Parameters
        ----------
        uuid_ : str
            ioFog node id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HalInfo
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.io_fog.get_fog_hal_usb_info(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fog_hal_usb_info(uuid_, request_options=request_options)
        return _response.data
