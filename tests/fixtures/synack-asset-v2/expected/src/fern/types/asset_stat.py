

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_type_total import AssetTypeTotal


class AssetStat(UniversalBaseModel):
    """
    Stats for assets within a single organization.
    """

    active_assets: typing_extensions.Annotated[
        typing.Optional[typing.List[AssetTypeTotal]],
        FieldMetadata(alias="activeAssets"),
        pydantic.Field(alias="activeAssets", description="Totals for active assets."),
    ] = None
    """
    Totals for active assets.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
