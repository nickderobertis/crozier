

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_name import JobName


class QueueJobResponseDto(UniversalBaseModel):
    data: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Job data payload
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Job ID
    """

    name: JobName
    timestamp: int = pydantic.Field()
    """
    Job creation timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
