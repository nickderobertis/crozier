

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_wallet import AssetWallet
from .paginated_asset_wallet_response_paging import PaginatedAssetWalletResponsePaging


class PaginatedAssetWalletResponse(UniversalBaseModel):
    asset_wallets: typing_extensions.Annotated[
        typing.Optional[typing.List[AssetWallet]],
        FieldMetadata(alias="assetWallets"),
        pydantic.Field(alias="assetWallets"),
    ] = None
    paging: typing.Optional[PaginatedAssetWalletResponsePaging] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
