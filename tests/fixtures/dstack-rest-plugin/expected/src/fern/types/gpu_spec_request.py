

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .accelerator_vendor import AcceleratorVendor
from .gpu_spec_request_count import GpuSpecRequestCount
from .gpu_spec_request_memory import GpuSpecRequestMemory
from .gpu_spec_request_name import GpuSpecRequestName
from .gpu_spec_request_total_memory import GpuSpecRequestTotalMemory


class GpuSpecRequest(UniversalBaseModel):
    vendor: typing.Optional[AcceleratorVendor] = pydantic.Field(default=None)
    """
    The vendor of the GPU/accelerator, one of: `nvidia`, `amd`, `google` (alias: `tpu`), `intel`
    """

    name: typing.Optional[GpuSpecRequestName] = pydantic.Field(default=None)
    """
    The name of the GPU (e.g., `A100` or `H100`)
    """

    count: typing.Optional[GpuSpecRequestCount] = pydantic.Field(default=None)
    """
    The number of GPUs
    """

    memory: typing.Optional[GpuSpecRequestMemory] = pydantic.Field(default=None)
    """
    The RAM size (e.g., `16GB`). Can be set to a range (e.g. `16GB..`, or `16GB..80GB`)
    """

    total_memory: typing.Optional[GpuSpecRequestTotalMemory] = pydantic.Field(default=None)
    """
    The total RAM size (e.g., `32GB`). Can be set to a range (e.g. `16GB..`, or `16GB..80GB`)
    """

    compute_capability: typing.Optional[typing.List[typing.Any]] = pydantic.Field(default=None)
    """
    The minimum compute capability of the GPU (e.g., `7.5`)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
