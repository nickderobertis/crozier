

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime


class ActivityTimestamps(UniversalBaseModel):
    """
    The date and time stamps that are common to authorized payment, captured payment, and refund transactions.
    """

    create_time: typing.Optional[DateTime] = None
    update_time: typing.Optional[DateTime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
