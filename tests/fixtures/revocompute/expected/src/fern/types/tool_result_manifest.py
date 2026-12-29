

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tool_call_id import ToolCallId


class ToolResultManifest(UniversalBaseModel):
    version: int
    tool_call_id: ToolCallId
    tool_type: str
    tool_version: str
    runtime_family: str
    runtime_identity: str
    inputs: typing.Dict[str, typing.List[typing.Dict[str, typing.Any]]]
    parameters: typing.Dict[str, typing.Any]
    outputs: typing.Dict[str, typing.List[typing.Dict[str, typing.Any]]]
    warnings: typing.List[typing.Dict[str, typing.Any]]
    provenance: typing.Optional[typing.Dict[str, typing.Any]] = None
    timing: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
