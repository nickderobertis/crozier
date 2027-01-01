

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_type import AssetType
from .uid import Uid


class RelatedAsset(UniversalBaseModel):
    asset_uid: typing_extensions.Annotated[
        typing.Optional[Uid], FieldMetadata(alias="assetUid"), pydantic.Field(alias="assetUid")
    ] = None
    asset_type: typing_extensions.Annotated[
        typing.Optional[AssetType], FieldMetadata(alias="assetType"), pydantic.Field(alias="assetType")
    ] = None
    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Derived human-readable text representation of the asset, based on assetType and other properties.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional label for the asset. If present, label is part of the derived property of asset location, which enables creation of multiple assets with different labels under a single organization.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
