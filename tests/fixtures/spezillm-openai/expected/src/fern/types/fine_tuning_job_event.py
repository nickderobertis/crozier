

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fine_tuning_job_event_level import FineTuningJobEventLevel
from .fine_tuning_job_event_object import FineTuningJobEventObject
from .fine_tuning_job_event_type import FineTuningJobEventType


class FineTuningJobEvent(UniversalBaseModel):
    """
    Fine-tuning job event object
    """

    object: FineTuningJobEventObject = pydantic.Field()
    """
    The object type, which is always "fine_tuning.job.event".
    """

    id: str = pydantic.Field()
    """
    The object identifier.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the fine-tuning job was created.
    """

    level: FineTuningJobEventLevel = pydantic.Field()
    """
    The log level of the event.
    """

    message: str = pydantic.Field()
    """
    The message of the event.
    """

    type: typing.Optional[FineTuningJobEventType] = pydantic.Field(default=None)
    """
    The type of event.
    """

    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The data associated with the event.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
