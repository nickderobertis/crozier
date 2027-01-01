

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .log_end_error import LogEndError
from .log_end_status import LogEndStatus


class LogEnd(UniversalBaseModel):
    """
    The last event of a log stream.
    """

    error: typing.Optional[LogEndError] = pydantic.Field(default=None)
    """
    Present when the build failed.
    """

    status: LogEndStatus = pydantic.Field()
    """
    How the build ended. `building` is sent only by a stream without `follow=1`, for a deploy that has not left building.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
