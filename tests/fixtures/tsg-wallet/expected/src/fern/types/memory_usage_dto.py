

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MemoryUsageDto(UniversalBaseModel):
    does_zap_garbage: float
    external_memory: float
    heap_size_limit: float
    malloced_memory: float
    number_of_detached_contexts: float
    number_of_native_contexts: float
    peak_malloced_memory: float
    total_available_size: float
    total_global_handles_size: float
    total_heap_size: float
    total_heap_size_executable: float
    total_physical_size: float
    used_global_handles_size: float
    used_heap_size: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
