

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QueueStatisticsDto(UniversalBaseModel):
    active: int = pydantic.Field()
    """
    Number of active jobs
    """

    completed: int = pydantic.Field()
    """
    Number of completed jobs
    """

    delayed: int = pydantic.Field()
    """
    Number of delayed jobs
    """

    failed: int = pydantic.Field()
    """
    Number of failed jobs
    """

    paused: int = pydantic.Field()
    """
    Number of paused jobs
    """

    waiting: int = pydantic.Field()
    """
    Number of waiting jobs
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
