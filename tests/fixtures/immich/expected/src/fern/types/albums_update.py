

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_order import AssetOrder


class AlbumsUpdate(UniversalBaseModel):
    """
    Album preferences
    """

    default_asset_order: typing_extensions.Annotated[
        typing.Optional[AssetOrder], FieldMetadata(alias="defaultAssetOrder"), pydantic.Field(alias="defaultAssetOrder")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
