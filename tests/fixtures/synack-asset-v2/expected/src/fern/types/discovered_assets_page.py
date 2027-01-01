

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .array_of_asset_summaries import ArrayOfAssetSummaries
from .discovered_assets_totals import DiscoveredAssetsTotals


class DiscoveredAssetsPage(UniversalBaseModel):
    total_by_status: typing_extensions.Annotated[
        typing.Optional[DiscoveredAssetsTotals],
        FieldMetadata(alias="totalByStatus"),
        pydantic.Field(alias="totalByStatus"),
    ] = None
    discovered_assets: typing_extensions.Annotated[
        typing.Optional[ArrayOfAssetSummaries],
        FieldMetadata(alias="discoveredAssets"),
        pydantic.Field(alias="discoveredAssets"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
