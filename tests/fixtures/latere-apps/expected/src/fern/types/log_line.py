

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .log_line_src import LogLineSrc


class LogLine(UniversalBaseModel):
    """
    One line of a build log.
    """

    component: str = pydantic.Field()
    """
    The component whose log the line belongs to.
    """

    line: str = pydantic.Field()
    """
    The text of the line.
    """

    seq: int = pydantic.Field()
    """
    The line's number within its component's log.
    """

    src: LogLineSrc = pydantic.Field()
    """
    The step of the build that wrote the line.
    """

    ts: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
