

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ClipParams(UniversalBaseModel):
    start_time_ms: float = pydantic.Field()
    """
    Start time (milliseconds) of clip in source media
    """

    end_time_ms: float = pydantic.Field()
    """
    End time (milliseconds) of clip in source media
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
