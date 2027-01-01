

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fiat_account_type import FiatAccountType
from .fiat_asset import FiatAsset


class FiatAccount(UniversalBaseModel):
    id: typing.Optional[str] = None
    type: typing.Optional[FiatAccountType] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name of the fiat account
    """

    address: typing.Optional[str] = None
    assets: typing.Optional[typing.List[FiatAsset]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
