

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cbuae_balance import CbuaeBalance
from .meta import Meta


class BalancesResponse(UniversalBaseModel):
    """
    List of Balances for an Account.
    """

    data: typing.Optional[typing.List[CbuaeBalance]] = pydantic.Field(default=None)
    """
    Primary data for the resource
    """

    meta: typing.Optional[Meta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
