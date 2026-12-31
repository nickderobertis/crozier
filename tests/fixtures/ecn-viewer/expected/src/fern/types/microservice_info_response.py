

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .microservice_info_response_envs_item import MicroserviceInfoResponseEnvsItem
from .microservice_info_response_images_item import MicroserviceInfoResponseImagesItem
from .microservice_info_response_status import MicroserviceInfoResponseStatus
from .nats_config_object import NatsConfigObject
from .port_mappings_response import PortMappingsResponse
from .volume_mapping_request import VolumeMappingRequest


class MicroserviceInfoResponse(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    name: typing.Optional[str] = None
    config: typing.Optional[str] = None
    annotations: typing.Optional[str] = None
    host_network_mode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hostNetworkMode"), pydantic.Field(alias="hostNetworkMode")
    ] = None
    is_privileged: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPrivileged"), pydantic.Field(alias="isPrivileged")
    ] = None
    log_limit: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="logLimit"), pydantic.Field(alias="logLimit")
    ] = None
    images: typing.Optional[typing.List[MicroserviceInfoResponseImagesItem]] = None
    iofog_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="iofogUuid"), pydantic.Field(alias="iofogUuid")
    ] = None
    envs: typing.Optional[typing.List[MicroserviceInfoResponseEnvsItem]] = None
    run_as_user: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="runAsUser"), pydantic.Field(alias="runAsUser")
    ] = None
    platform: typing.Optional[str] = None
    runtime: typing.Optional[str] = None
    cdi_devices: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="cdiDevices"), pydantic.Field(alias="cdiDevices")
    ] = None
    cap_add: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="capAdd"), pydantic.Field(alias="capAdd")
    ] = None
    cap_drop: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="capDrop"), pydantic.Field(alias="capDrop")
    ] = None
    cmd: typing.Optional[typing.List[str]] = None
    volume_mappings: typing_extensions.Annotated[
        typing.Optional[typing.List[VolumeMappingRequest]],
        FieldMetadata(alias="volumeMappings"),
        pydantic.Field(alias="volumeMappings"),
    ] = None
    ports: typing.Optional[typing.List[PortMappingsResponse]] = None
    nats_access: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="natsAccess"), pydantic.Field(alias="natsAccess")
    ] = None
    nats_config: typing_extensions.Annotated[
        typing.Optional[NatsConfigObject], FieldMetadata(alias="natsConfig"), pydantic.Field(alias="natsConfig")
    ] = None
    status: typing.Optional[MicroserviceInfoResponseStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
