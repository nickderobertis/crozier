

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .next_turn_charge import NextTurnCharge
from .price import Price


class NextTurn(UniversalBaseModel):
    """
    What the next turn on the level costs the caller now, from the model a message would run. Present when the level is available.
    """

    charge: NextTurnCharge = pydantic.Field()
    """
    `none` when the turn runs a free model, which costs the caller nothing; `credit` when it runs a model with a price, charged to the wallet of the caller's context.
    """

    free_again_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    With `credit`: when the free turns that kept a free model from running open again. Absent when free turns are not what kept it out.
    """

    price: typing.Optional[Price] = pydantic.Field(default=None)
    """
    With `credit`: the price of the model the turn would run, which is not named.
    """

    sponsored_only: typing.Optional[bool] = pydantic.Field(default=None)
    """
    With `credit`: true when the wallet has never held bought credit, so the turn draws on the credit Latere gave alone.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
