

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .xb_settlement_asset_id import XbSettlementAssetId


class XbSettlementAsset(UniversalBaseModel):
    amount: str
    asset_id: typing_extensions.Annotated[
        typing.Optional[XbSettlementAssetId], FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
