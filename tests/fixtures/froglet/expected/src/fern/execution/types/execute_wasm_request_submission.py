

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExecuteWasmRequestSubmission(UniversalBaseModel):
    """
    WASM submission details.
    """

    schema_version: str
    submission_type: str
    workload: typing.Dict[str, typing.Any]
    module_bytes_hex: str = pydantic.Field()
    """
    Hex-encoded WASM module bytes. Max 512 KiB hex.
    """

    input: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Input value passed to the WASM entrypoint.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
