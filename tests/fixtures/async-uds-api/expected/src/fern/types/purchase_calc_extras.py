

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PurchaseCalcExtras(UniversalBaseModel):
    """
    Additional payments will not be taken into account by the loyalty program.
    """

    delivery: typing.Optional[float] = pydantic.Field(default=None)
    """
    Delivery cost (in currency units).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
