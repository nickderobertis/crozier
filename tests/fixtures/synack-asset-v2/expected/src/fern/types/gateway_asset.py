

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset_gateway import AssetGateway
from .asset_uid import AssetUid


class GatewayAsset(AssetGateway):
    asset_uid: typing_extensions.Annotated[
        typing.Optional[AssetUid], FieldMetadata(alias="assetUid"), pydantic.Field(alias="assetUid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
