

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_conclusion import JobConclusion
from .job_status import JobStatus
from .job_step import JobStep


class Job(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The id of the job.
    """

    run_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The id of the associated workflow run.
    """

    run_url: typing.Optional[str] = None
    run_attempt: typing.Optional[int] = None
    node_id: typing.Optional[str] = None
    head_sha: typing.Optional[str] = None
    url: typing.Optional[str] = None
    html_url: typing.Optional[str] = None
    status: typing.Optional[JobStatus] = None
    conclusion: typing.Optional[JobConclusion] = None
    created_at: typing.Optional[dt.datetime] = None
    started_at: typing.Optional[dt.datetime] = None
    completed_at: typing.Optional[dt.datetime] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the job.
    """

    steps: typing.Optional[typing.List[JobStep]] = None
    labels: typing.Optional[typing.List[str]] = None
    runner_id: typing.Optional[int] = None
    runner_name: typing.Optional[str] = None
    runner_group_id: typing.Optional[int] = None
    runner_group_name: typing.Optional[str] = None
    workflow_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
