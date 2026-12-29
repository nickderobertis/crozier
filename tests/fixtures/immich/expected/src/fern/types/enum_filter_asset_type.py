

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_type_enum import AssetTypeEnum


class EnumFilterAssetType(UniversalBaseModel):
    eq: typing.Optional[AssetTypeEnum] = None
    in_: typing_extensions.Annotated[
        typing.Optional[typing.List[AssetTypeEnum]], FieldMetadata(alias="in"), pydantic.Field(alias="in")
    ] = None
    ne: typing.Optional[AssetTypeEnum] = None
    not_in: typing_extensions.Annotated[
        typing.Optional[typing.List[AssetTypeEnum]], FieldMetadata(alias="notIn"), pydantic.Field(alias="notIn")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
