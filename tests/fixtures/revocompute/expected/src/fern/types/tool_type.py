

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tool_file_role import ToolFileRole


class ToolType(UniversalBaseModel):
    id: str
    display_name: str
    summary: str
    guidance: str
    version: str
    runtime_family: str
    runtime_identity: str
    inputs: typing.List[ToolFileRole]
    outputs: typing.List[ToolFileRole]
    timeout_seconds: int
    available: typing.Optional[bool] = None
    parameters_url: typing.Optional[str] = None
    call_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
