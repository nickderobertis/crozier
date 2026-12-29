

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserRoundStats(UniversalBaseModel):
    """
    User statistics for a round
    """

    pages_today: typing.Optional[int] = None
    pages_yesterday: typing.Optional[int] = None
    pages_total: typing.Optional[int] = None
    current_rank: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
