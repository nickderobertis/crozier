

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_template_create_request_application_microservices_item_envs_item import (
    ApplicationTemplateCreateRequestApplicationMicroservicesItemEnvsItem,
)
from .application_template_create_request_application_microservices_item_images_item import (
    ApplicationTemplateCreateRequestApplicationMicroservicesItemImagesItem,
)
from .nats_config_object import NatsConfigObject
from .port_mappings_request import PortMappingsRequest
from .volume_mapping import VolumeMapping


class ApplicationTemplateCreateRequestApplicationMicroservicesItem(UniversalBaseModel):
    name: typing.Optional[str] = None
    config: typing.Optional[str] = None
    annotations: typing.Optional[str] = None
    catalog_item_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="catalogItemId"), pydantic.Field(alias="catalogItemId")
    ] = None
    registry_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="registryId"), pydantic.Field(alias="registryId")
    ] = None
    images: typing.Optional[typing.List[ApplicationTemplateCreateRequestApplicationMicroservicesItemImagesItem]] = None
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
    log_size: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="logSize"), pydantic.Field(alias="logSize")
    ] = None
    rebuild: typing.Optional[bool] = None
    volume_mappings: typing_extensions.Annotated[
        typing.Optional[typing.List[VolumeMapping]],
        FieldMetadata(alias="volumeMappings"),
        pydantic.Field(alias="volumeMappings"),
    ] = None
    envs: typing.Optional[typing.List[ApplicationTemplateCreateRequestApplicationMicroservicesItemEnvsItem]] = None
    run_as_user: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="runAsUser"), pydantic.Field(alias="runAsUser")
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
    ports: typing.Optional[typing.List[PortMappingsRequest]] = None
    nats_config: typing_extensions.Annotated[
        typing.Optional[NatsConfigObject], FieldMetadata(alias="natsConfig"), pydantic.Field(alias="natsConfig")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
