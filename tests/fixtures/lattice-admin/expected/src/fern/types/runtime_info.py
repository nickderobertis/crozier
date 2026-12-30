

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RuntimeInfo(UniversalBaseModel):
    goroutines: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of goroutines
    """

    memory_alloc: typing.Optional[int] = pydantic.Field(default=None)
    """
    Allocated memory in bytes
    """

    memory_total_alloc: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total allocated memory in bytes
    """

    memory_sys: typing.Optional[int] = pydantic.Field(default=None)
    """
    System memory in bytes
    """

    num_gc: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of GC cycles
    """

    go_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Go runtime version
    """

    num_cpu: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of CPUs
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
