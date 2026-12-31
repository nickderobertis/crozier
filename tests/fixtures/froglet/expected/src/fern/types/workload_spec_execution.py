

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkloadSpecExecution(UniversalBaseModel):
    execution: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
