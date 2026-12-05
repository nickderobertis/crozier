

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_job_status import BatchJobStatus


class DockerImageBatchJob(UniversalBaseModel):
    """
    This is the entity-layer class for a Docker Image Batch Job, i.e. a batch job
    created via the "supply a docker image for a k8s job" API.
    """

    id: str
    created_by: str
    owner: str
    created_at: dt.datetime
    completed_at: typing.Optional[dt.datetime] = None
    status: BatchJobStatus
    annotations: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    override_job_max_runtime_s: typing.Optional[int] = None
    num_workers: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
