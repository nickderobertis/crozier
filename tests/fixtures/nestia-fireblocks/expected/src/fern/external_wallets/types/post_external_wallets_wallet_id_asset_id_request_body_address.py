

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PostExternalWalletsWalletIdAssetIdRequestBodyAddress(UniversalBaseModel):
    address: str = pydantic.Field()
    """
    The wallet's address (or xpub) of the wallet
    """

    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    For XRP wallets, the destination tag; for EOS/XLM, the memo; for the fiat providers (BLINC by BCB Group), the Bank Transfer Description
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
