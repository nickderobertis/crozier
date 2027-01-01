

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_type_response_type import AssetTypeResponseType


class AssetTypeResponse(UniversalBaseModel):
    id: str
    name: str
    type: AssetTypeResponseType
    contract_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contractAddress"), pydantic.Field(alias="contractAddress")
    ] = None
    native_asset: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nativeAsset"), pydantic.Field(alias="nativeAsset")
    ] = None
    decimals: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
