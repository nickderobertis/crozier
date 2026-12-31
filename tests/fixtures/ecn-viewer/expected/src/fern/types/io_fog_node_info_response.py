

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .io_fog_node_info_response_nats_mode import IoFogNodeInfoResponseNatsMode
from .io_fog_node_info_response_router_mode import IoFogNodeInfoResponseRouterMode


class IoFogNodeInfoResponse(UniversalBaseModel):
    last_active: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="lastActive"), pydantic.Field(alias="lastActive")
    ] = None
    daemon_operating_duration: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="daemonOperatingDuration"),
        pydantic.Field(alias="daemonOperatingDuration"),
    ] = None
    daemon_last_start: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="daemonLastStart"), pydantic.Field(alias="daemonLastStart")
    ] = None
    repository_count: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="repositoryCount"), pydantic.Field(alias="repositoryCount")
    ] = None
    system_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="systemTime"), pydantic.Field(alias="systemTime")
    ] = None
    last_status_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="lastStatusTime"), pydantic.Field(alias="lastStatusTime")
    ] = None
    processed_messages: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="processedMessages"), pydantic.Field(alias="processedMessages")
    ] = None
    last_command_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="lastCommandTime"), pydantic.Field(alias="lastCommandTime")
    ] = None
    log_file_count: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="logFileCount"), pydantic.Field(alias="logFileCount")
    ] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    name: typing.Optional[str] = None
    location: typing.Optional[str] = None
    gps_mode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gpsMode"), pydantic.Field(alias="gpsMode")
    ] = None
    latitude: typing.Optional[float] = None
    longitude: typing.Optional[float] = None
    description: typing.Optional[str] = None
    daemon_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="daemonStatus"), pydantic.Field(alias="daemonStatus")
    ] = None
    memory_usage: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="memoryUsage"), pydantic.Field(alias="memoryUsage")
    ] = None
    disk_usage: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="diskUsage"), pydantic.Field(alias="diskUsage")
    ] = None
    cpu_usage: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="cpuUsage"), pydantic.Field(alias="cpuUsage")
    ] = None
    memory_violation: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="memoryViolation"), pydantic.Field(alias="memoryViolation")
    ] = None
    disk_violation: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="diskViolation"), pydantic.Field(alias="diskViolation")
    ] = None
    cpu_violation: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="cpuViolation"), pydantic.Field(alias="cpuViolation")
    ] = None
    system_total_cpu: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="systemTotalCpu"), pydantic.Field(alias="systemTotalCpu")
    ] = None
    catalog_item_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="catalogItemStatus"), pydantic.Field(alias="catalogItemStatus")
    ] = None
    repository_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="repositoryStatus"), pydantic.Field(alias="repositoryStatus")
    ] = None
    ip_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ipAddress"), pydantic.Field(alias="ipAddress")
    ] = None
    ip_address_external: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ipAddressExternal"), pydantic.Field(alias="ipAddressExternal")
    ] = None
    catalog_item_message_counts: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="catalogItemMessageCounts"),
        pydantic.Field(alias="catalogItemMessageCounts"),
    ] = None
    message_speed: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="messageSpeed"), pydantic.Field(alias="messageSpeed")
    ] = None
    network_interface: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="networkInterface"), pydantic.Field(alias="networkInterface")
    ] = None
    docker_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dockerUrl"), pydantic.Field(alias="dockerUrl")
    ] = None
    container_engine: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="containerEngine"), pydantic.Field(alias="containerEngine")
    ] = None
    deployment_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deploymentType"), pydantic.Field(alias="deploymentType")
    ] = None
    disk_limit: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="diskLimit"), pydantic.Field(alias="diskLimit")
    ] = None
    disk_directory: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="diskDirectory"), pydantic.Field(alias="diskDirectory")
    ] = None
    memory_limit: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="memoryLimit"), pydantic.Field(alias="memoryLimit")
    ] = None
    cpu_limit: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="cpuLimit"), pydantic.Field(alias="cpuLimit")
    ] = None
    log_limit: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="logLimit"), pydantic.Field(alias="logLimit")
    ] = None
    log_directory: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="logDirectory"), pydantic.Field(alias="logDirectory")
    ] = None
    bluetooth_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="bluetoothEnabled"), pydantic.Field(alias="bluetoothEnabled")
    ] = None
    abstracted_hardware_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="abstractedHardwareEnabled"),
        pydantic.Field(alias="abstractedHardwareEnabled"),
    ] = None
    version: typing.Optional[str] = None
    is_ready_to_upgrade: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isReadyToUpgrade"), pydantic.Field(alias="isReadyToUpgrade")
    ] = None
    is_ready_to_rollback: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isReadyToRollback"), pydantic.Field(alias="isReadyToRollback")
    ] = None
    status_frequency: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="statusFrequency"), pydantic.Field(alias="statusFrequency")
    ] = None
    change_frequency: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="changeFrequency"), pydantic.Field(alias="changeFrequency")
    ] = None
    device_scan_frequency: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="deviceScanFrequency"), pydantic.Field(alias="deviceScanFrequency")
    ] = None
    tunnel: typing.Optional[str] = None
    watchdog_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="watchdogEnabled"), pydantic.Field(alias="watchdogEnabled")
    ] = None
    docker_pruning_frequency: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dockerPruningFrequency"),
        pydantic.Field(alias="dockerPruningFrequency"),
    ] = None
    available_disk_threshold: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="availableDiskThreshold"),
        pydantic.Field(alias="availableDiskThreshold"),
    ] = None
    log_level: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="logLevel"), pydantic.Field(alias="logLevel")
    ] = None
    is_system: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isSystem"), pydantic.Field(alias="isSystem")
    ] = None
    router_id: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="routerId"), pydantic.Field(alias="routerId")
    ] = None
    create_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="createAt"), pydantic.Field(alias="createAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    fog_type_id: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="fogTypeId"), pydantic.Field(alias="fogTypeId")
    ] = None
    router_mode: typing_extensions.Annotated[
        typing.Optional[IoFogNodeInfoResponseRouterMode],
        FieldMetadata(alias="routerMode"),
        pydantic.Field(alias="routerMode"),
    ] = None
    messaging_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="messagingPort"), pydantic.Field(alias="messagingPort")
    ] = None
    upstream_routers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="upstreamRouters"),
        pydantic.Field(alias="upstreamRouters"),
    ] = None
    nats_mode: typing_extensions.Annotated[
        typing.Optional[IoFogNodeInfoResponseNatsMode],
        FieldMetadata(alias="natsMode"),
        pydantic.Field(alias="natsMode"),
    ] = None
    nats_server_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="natsServerPort"), pydantic.Field(alias="natsServerPort")
    ] = None
    nats_leaf_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="natsLeafPort"), pydantic.Field(alias="natsLeafPort")
    ] = None
    nats_cluster_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="natsClusterPort"), pydantic.Field(alias="natsClusterPort")
    ] = None
    nats_mqtt_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="natsMqttPort"), pydantic.Field(alias="natsMqttPort")
    ] = None
    nats_http_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="natsHttpPort"), pydantic.Field(alias="natsHttpPort")
    ] = None
    js_storage_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jsStorageSize"),
        pydantic.Field(
            alias="jsStorageSize", description="JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb."
        ),
    ] = None
    """
    JetStream max file store (e.g. 10g). Units m, mb, g, gb, t, tb.
    """

    js_memory_store_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jsMemoryStoreSize"),
        pydantic.Field(
            alias="jsMemoryStoreSize", description="JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb."
        ),
    ] = None
    """
    JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.
    """

    upstream_nats_servers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="upstreamNatsServers"),
        pydantic.Field(alias="upstreamNatsServers"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
