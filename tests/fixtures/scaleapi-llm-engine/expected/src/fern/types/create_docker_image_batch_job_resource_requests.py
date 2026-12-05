

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_docker_image_batch_job_resource_requests_cpus import CreateDockerImageBatchJobResourceRequestsCpus
from .create_docker_image_batch_job_resource_requests_memory import CreateDockerImageBatchJobResourceRequestsMemory
from .create_docker_image_batch_job_resource_requests_storage import CreateDockerImageBatchJobResourceRequestsStorage
from .gpu_type import GpuType


class CreateDockerImageBatchJobResourceRequests(UniversalBaseModel):
    cpus: typing.Optional[CreateDockerImageBatchJobResourceRequestsCpus] = None
    memory: typing.Optional[CreateDockerImageBatchJobResourceRequestsMemory] = None
    gpus: typing.Optional[int] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[CreateDockerImageBatchJobResourceRequestsStorage] = None
    nodes_per_worker: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
