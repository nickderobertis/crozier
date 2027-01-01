

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ResolvedPublicationLimits(UniversalBaseModel):
    max_input_bytes: int
    max_runtime_ms: int
    max_memory_bytes: int
    max_output_bytes: int
    fuel_limit: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
