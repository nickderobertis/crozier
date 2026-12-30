

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .architecture import Architecture
from .cloud_provider import CloudProvider


class HtcRegionAdminSettings(UniversalBaseModel):
    region: typing.Optional[str] = None
    enabled: typing.Optional[bool] = None
    weight: typing.Optional[float] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    supported_architectures: typing_extensions.Annotated[
        typing.Optional[typing.List[Architecture]],
        FieldMetadata(alias="supportedArchitectures"),
        pydantic.Field(alias="supportedArchitectures"),
    ] = None
    cloud_provider: typing_extensions.Annotated[
        typing.Optional[CloudProvider], FieldMetadata(alias="cloudProvider"), pydantic.Field(alias="cloudProvider")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
