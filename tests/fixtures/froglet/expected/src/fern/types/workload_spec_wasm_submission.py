

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkloadSpecWasmSubmission(UniversalBaseModel):
    """
    Inline WASM module bytes (hex) plus input value.
    """

    schema_version: typing.Optional[str] = None
    submission_type: typing.Optional[str] = None
    workload: typing.Optional[typing.Dict[str, typing.Any]] = None
    module_bytes_hex: typing.Optional[str] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
