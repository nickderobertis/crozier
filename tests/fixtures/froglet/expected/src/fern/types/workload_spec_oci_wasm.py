

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workload_spec_oci_wasm_submission import WorkloadSpecOciWasmSubmission


class WorkloadSpecOciWasm(UniversalBaseModel):
    submission: WorkloadSpecOciWasmSubmission = pydantic.Field()
    """
    OCI image reference for a WASM module.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
