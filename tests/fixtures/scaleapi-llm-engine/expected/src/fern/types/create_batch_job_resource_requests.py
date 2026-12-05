

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_batch_job_resource_requests_cpus import CreateBatchJobResourceRequestsCpus
from .create_batch_job_resource_requests_memory import CreateBatchJobResourceRequestsMemory
from .create_batch_job_resource_requests_storage import CreateBatchJobResourceRequestsStorage
from .gpu_type import GpuType


class CreateBatchJobResourceRequests(UniversalBaseModel):
    cpus: typing.Optional[CreateBatchJobResourceRequestsCpus] = None
    memory: typing.Optional[CreateBatchJobResourceRequestsMemory] = None
    gpus: typing.Optional[int] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[CreateBatchJobResourceRequestsStorage] = None
    max_workers: typing.Optional[int] = None
    per_worker: typing.Optional[int] = None
    concurrent_requests_per_worker: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
