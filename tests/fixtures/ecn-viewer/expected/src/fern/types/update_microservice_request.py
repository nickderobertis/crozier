

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nats_config_object import NatsConfigObject
from .update_microservice_request_images_item import UpdateMicroserviceRequestImagesItem
from .update_microservice_request_service_account import UpdateMicroserviceRequestServiceAccount
from .volume_mapping import VolumeMapping


class UpdateMicroserviceRequest(UniversalBaseModel):
    name: typing.Optional[str] = None
    config: typing.Optional[str] = None
    annotations: typing.Optional[str] = None
    rebuild: typing.Optional[bool] = None
    iofog_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="iofogUuid"), pydantic.Field(alias="iofogUuid")
    ] = None
    agent_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="agentName"), pydantic.Field(alias="agentName")
    ] = None
    host_network_mode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hostNetworkMode"), pydantic.Field(alias="hostNetworkMode")
    ] = None
    is_privileged: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPrivileged"), pydantic.Field(alias="isPrivileged")
    ] = None
    log_limit: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="logLimit"), pydantic.Field(alias="logLimit")
    ] = None
    volume_mappings: typing_extensions.Annotated[
        typing.Optional[typing.List[VolumeMapping]],
        FieldMetadata(alias="volumeMappings"),
        pydantic.Field(alias="volumeMappings"),
    ] = None
    images: typing.Optional[typing.List[UpdateMicroserviceRequestImagesItem]] = None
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
    nats_config: typing_extensions.Annotated[
        typing.Optional[NatsConfigObject], FieldMetadata(alias="natsConfig"), pydantic.Field(alias="natsConfig")
    ] = None
    service_account: typing_extensions.Annotated[
        typing.Optional[UpdateMicroserviceRequestServiceAccount],
        FieldMetadata(alias="serviceAccount"),
        pydantic.Field(alias="serviceAccount"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
