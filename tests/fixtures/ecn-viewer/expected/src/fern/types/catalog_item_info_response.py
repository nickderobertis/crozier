

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .info_type_response import InfoTypeResponse
from .microservice_container_images import MicroserviceContainerImages


class CatalogItemInfoResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    category: typing.Optional[str] = None
    publisher: typing.Optional[str] = None
    disk_required: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="diskRequired"), pydantic.Field(alias="diskRequired")
    ] = None
    ram_required: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="ramRequired"), pydantic.Field(alias="ramRequired")
    ] = None
    picture: typing.Optional[str] = None
    is_public: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPublic"), pydantic.Field(alias="isPublic")
    ] = None
    registry_id: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="registryId"), pydantic.Field(alias="registryId")
    ] = None
    input_type: typing_extensions.Annotated[
        typing.Optional[InfoTypeResponse], FieldMetadata(alias="inputType"), pydantic.Field(alias="inputType")
    ] = None
    output_type: typing_extensions.Annotated[
        typing.Optional[InfoTypeResponse], FieldMetadata(alias="outputType"), pydantic.Field(alias="outputType")
    ] = None
    config_example: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="configExample"), pydantic.Field(alias="configExample")
    ] = None
    images: typing.Optional[MicroserviceContainerImages] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
