

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cpu_architecture import CpuArchitecture
from .cpu_spec_request_count import CpuSpecRequestCount


class CpuSpecRequest(UniversalBaseModel):
    arch: typing.Optional[CpuArchitecture] = pydantic.Field(default=None)
    """
    The CPU architecture, one of: `x86`, `arm`
    """

    count: typing.Optional[CpuSpecRequestCount] = pydantic.Field(default=None)
    """
    The number of CPU cores
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
