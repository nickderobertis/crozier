

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scheduled_job_update_frequency import ScheduledJobUpdateFrequency
from .scheduled_job_update_job_type import ScheduledJobUpdateJobType
from .scheduled_job_update_output_channels import ScheduledJobUpdateOutputChannels


class ScheduledJobUpdate(UniversalBaseModel):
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

    frequency: typing.Optional[ScheduledJobUpdateFrequency] = None
    job_type: typing.Optional[ScheduledJobUpdateJobType] = pydantic.Field(default=None)
    """
    The type of job to be performed
    """

    output_channels: typing.Optional[ScheduledJobUpdateOutputChannels] = pydantic.Field(default=None)
    """
    An object describing how the output of the job should be communicated
    """

    project_id: typing.Optional[int] = pydantic.Field(default=None)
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
