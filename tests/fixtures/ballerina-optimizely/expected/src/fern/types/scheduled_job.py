

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scheduled_job_frequency import ScheduledJobFrequency
from .scheduled_job_job_type import ScheduledJobJobType
from .scheduled_job_output_channels import ScheduledJobOutputChannels


class ScheduledJob(UniversalBaseModel):
    account_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The account that the job is associated with
    """

    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the Scheduled Job is archived
    """

    campaign_ids: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    A list of campaign_ids that should be considered during the job
    """

    experiment_ids: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    A list of experiment_ids that should be considered during the job
    """

    frequency: ScheduledJobFrequency = pydantic.Field()
    """
    How often the job should be performed
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Scheduled Job
    """

    job_type: ScheduledJobJobType = pydantic.Field()
    """
    The type of job to be performed
    """

    output_channels: typing.Optional[ScheduledJobOutputChannels] = pydantic.Field(default=None)
    """
    An object describing how the output of the job should be communicated
    """

    project_id: int = pydantic.Field()
    """
    The project that the job is associated with
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
