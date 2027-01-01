

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .wallet_asset import WalletAsset


class UnmanagedWallet(UniversalBaseModel):
    id: str
    name: str
    customer_ref_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="customerRefId"), pydantic.Field(alias="customerRefId")
    ] = None
    assets: typing.Optional[typing.List[WalletAsset]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
