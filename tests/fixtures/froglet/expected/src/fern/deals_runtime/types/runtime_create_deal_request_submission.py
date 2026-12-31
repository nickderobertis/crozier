

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RuntimeCreateDealRequestSubmission(UniversalBaseModel):
    """
    OCI image reference for a WASM module.
    """

    schema_version: typing.Optional[str] = None
    submission_type: typing.Optional[str] = None
    workload: typing.Optional[typing.Dict[str, typing.Any]] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
