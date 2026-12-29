

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .output import Output


class FrontendNodeRequestOutput(UniversalBaseModel):
    template: typing.Dict[str, typing.Any]
    description: typing.Optional[str] = None
    icon: typing.Optional[str] = None
    is_input: typing.Optional[bool] = None
    is_output: typing.Optional[bool] = None
    is_composition: typing.Optional[bool] = None
    base_classes: typing.List[str]
    name: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    priority: typing.Optional[int] = None
    documentation: typing.Optional[str] = None
    minimized: typing.Optional[bool] = None
    custom_fields: typing.Optional[typing.Dict[str, typing.Any]] = None
    output_types: typing.Optional[typing.List[str]] = None
    full_path: typing.Optional[str] = None
    pinned: typing.Optional[bool] = None
    conditional_paths: typing.Optional[typing.List[str]] = None
    frozen: typing.Optional[bool] = None
    outputs: typing.Optional[typing.List[Output]] = None
    field_order: typing.Optional[typing.List[str]] = None
    beta: typing.Optional[bool] = None
    legacy: typing.Optional[bool] = None
    replacement: typing.Optional[typing.List[str]] = None
    error: typing.Optional[str] = None
    edited: typing.Optional[bool] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    tool_mode: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
