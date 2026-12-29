

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fee_tier import FeeTier


class FeeScheduleItems(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the fee schedule.
    """

    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the fee schedule.
    """

    tiers: typing.Optional[typing.List[FeeTier]] = pydantic.Field(default=None)
    """
    A list of fee tiers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
