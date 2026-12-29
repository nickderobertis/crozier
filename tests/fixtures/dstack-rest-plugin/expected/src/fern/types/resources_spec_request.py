

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .resources_spec_request_cpu import ResourcesSpecRequestCpu
from .resources_spec_request_disk import ResourcesSpecRequestDisk
from .resources_spec_request_gpu import ResourcesSpecRequestGpu
from .resources_spec_request_memory import ResourcesSpecRequestMemory
from .resources_spec_request_shm_size import ResourcesSpecRequestShmSize


class ResourcesSpecRequest(UniversalBaseModel):
    cpu: typing.Optional[ResourcesSpecRequestCpu] = pydantic.Field(default=None)
    """
    The CPU requirements
    """

    memory: typing.Optional[ResourcesSpecRequestMemory] = pydantic.Field(default=None)
    """
    The RAM size (e.g., `8GB`)
    """

    shm_size: typing.Optional[ResourcesSpecRequestShmSize] = pydantic.Field(default=None)
    """
    The size of shared memory (e.g., `8GB`). If you are using parallel communicating processes (e.g., dataloaders in PyTorch), you may need to configure this
    """

    gpu: typing.Optional[ResourcesSpecRequestGpu] = pydantic.Field(default=None)
    """
    The GPU requirements
    """

    disk: typing.Optional[ResourcesSpecRequestDisk] = pydantic.Field(default=None)
    """
    The disk resources
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
