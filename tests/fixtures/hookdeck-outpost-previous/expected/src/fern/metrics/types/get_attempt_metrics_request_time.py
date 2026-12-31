

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetAttemptMetricsRequestTime(UniversalBaseModel):
    start: dt.datetime = pydantic.Field()
    """
    Start of the time range (inclusive). ISO 8601 timestamp.
    """

    end: dt.datetime = pydantic.Field()
    """
    End of the time range (exclusive). ISO 8601 timestamp.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
