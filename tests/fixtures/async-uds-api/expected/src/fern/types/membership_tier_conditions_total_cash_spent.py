

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MembershipTierConditionsTotalCashSpent(UniversalBaseModel):
    """
    Upgrade status when customer reaches that amount of cash spent.
    """

    target: typing.Optional[float] = pydantic.Field(default=None)
    """
    Amount of cash spent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
