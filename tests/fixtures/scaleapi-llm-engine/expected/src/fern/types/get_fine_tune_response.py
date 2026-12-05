

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_job_status import BatchJobStatus


class GetFineTuneResponse(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique ID of the fine tune
    """

    fine_tuned_model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the resulting fine-tuned model. This can be plugged into the Completion API ones the fine-tune is complete
    """

    status: BatchJobStatus = pydantic.Field()
    """
    Status of the requested fine tune.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
