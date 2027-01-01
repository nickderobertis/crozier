

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .log_level import LogLevel


class Log(UniversalBaseModel):
    timestamp: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix time in seconds since January 1, 1970.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Content of the log
    """

    service_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the service
    """

    endpoint: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the endpoint
    """

    level: typing.Optional[LogLevel] = pydantic.Field(default=None)
    """
    Level of criticality
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
