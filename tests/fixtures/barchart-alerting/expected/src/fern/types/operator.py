

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .operator_display import OperatorDisplay


class Operator(UniversalBaseModel):
    operator_id: typing.Optional[int] = None
    operator_type: typing.Optional[str] = None
    operator_name: typing.Optional[str] = None
    operand_options: typing.Optional[typing.List[str]] = None
    operand_literal: typing.Optional[bool] = None
    operand_display: typing.Optional[str] = None
    operand: typing.Optional[str] = None
    display: typing.Optional[OperatorDisplay] = None
    modifiers: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
