

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .update_io_fog_node_request_body_nats_mode import UpdateIoFogNodeRequestBodyNatsMode
from .update_io_fog_node_request_body_router_mode import UpdateIoFogNodeRequestBodyRouterMode


class UpdateIoFogNodeRequestBody(UniversalBaseModel):
    name: typing.Optional[str] = None
    location: typing.Optional[str] = None
    latitude: typing.Optional[float] = None
    longitude: typing.Optional[float] = None
    description: typing.Optional[str] = None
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
    log_file_count: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="logFileCount"), pydantic.Field(alias="logFileCount")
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
    bluetooth_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="bluetoothEnabled"), pydantic.Field(alias="bluetoothEnabled")
    ] = None
    watchdog_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="watchdogEnabled"), pydantic.Field(alias="watchdogEnabled")
    ] = None
    abstracted_hardware_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="abstractedHardwareEnabled"),
        pydantic.Field(alias="abstractedHardwareEnabled"),
    ] = None
    fog_type: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="fogType"), pydantic.Field(alias="fogType")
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
    router_mode: typing_extensions.Annotated[
        typing.Optional[UpdateIoFogNodeRequestBodyRouterMode],
        FieldMetadata(alias="routerMode"),
        pydantic.Field(alias="routerMode"),
    ] = None
    messaging_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="messagingPort"), pydantic.Field(alias="messagingPort")
    ] = None
    inter_router_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="interRouterPort"), pydantic.Field(alias="interRouterPort")
    ] = None
    edge_router_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="edgeRouterPort"), pydantic.Field(alias="edgeRouterPort")
    ] = None
    nats_mode: typing_extensions.Annotated[
        typing.Optional[UpdateIoFogNodeRequestBodyNatsMode],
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
    host: typing.Optional[str] = None
    tags: typing.Optional[typing.List[str]] = None
    upstream_routers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="upstreamRouters"),
        pydantic.Field(alias="upstreamRouters"),
    ] = None
    network_router: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="networkRouter"), pydantic.Field(alias="networkRouter")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
