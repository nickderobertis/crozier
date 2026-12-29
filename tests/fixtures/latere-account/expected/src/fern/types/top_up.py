

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TopUp(UniversalBaseModel):
    """
    What adding credit takes. Present when the deployment takes payments and the caller may add credit to the wallet: their own, or an organization's as its owner or admin, unless the organization pays after it spends.
    """

    min_micro: int = pydantic.Field()
    """
    The smallest amount a payment may be, in micro-USD.
    """

    spread_bps: int = pydantic.Field()
    """
    The share of a payment kept back, in basis points. A payment of `p` micro-USD adds `p - round(p * spread_bps / 10000) - spread_fixed_micro`, rounding half up, and never less than zero.
    """

    spread_fixed_micro: int = pydantic.Field()
    """
    The amount kept back from each payment, in micro-USD.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
