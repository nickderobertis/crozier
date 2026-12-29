

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .queue_name import QueueName
from .queue_statistics_dto import QueueStatisticsDto


class QueueResponseDto(UniversalBaseModel):
    is_paused: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isPaused"),
        pydantic.Field(alias="isPaused", description="Whether the queue is paused"),
    ]
    """
    Whether the queue is paused
    """

    name: QueueName
    statistics: QueueStatisticsDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
