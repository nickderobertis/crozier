

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RateFeeDetailResponse(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    The name of the fee, for example `ACH fee`, `Brazilian conciliation fee`, `Service fee`, etc.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text describing the fee.
    """

    amount: str = pydantic.Field()
    """
    The amount of asset applied. If `fee.details` is provided, `sum(fee.details.amount)` should be equals `fee.total`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
