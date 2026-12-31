

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workload_spec_wasm_submission import WorkloadSpecWasmSubmission


class WorkloadSpecWasm(UniversalBaseModel):
    submission: WorkloadSpecWasmSubmission = pydantic.Field()
    """
    Inline WASM module bytes (hex) plus input value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
