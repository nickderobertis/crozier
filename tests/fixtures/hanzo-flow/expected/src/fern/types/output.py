

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .output_options import OutputOptions


class Output(UniversalBaseModel):
    types: typing.Optional[typing.List[str]] = None
    selected: typing.Optional[str] = None
    name: str = pydantic.Field()
    """
    The name of the field.
    """

    hidden: typing.Optional[bool] = None
    display_name: typing.Optional[str] = None
    method: typing.Optional[str] = None
    value: typing.Optional[typing.Any] = None
    cache: typing.Optional[bool] = None
    required_inputs: typing.Optional[typing.List[str]] = None
    allows_loop: typing.Optional[bool] = None
    group_outputs: typing.Optional[bool] = None
    options: typing.Optional[OutputOptions] = None
    tool_mode: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
