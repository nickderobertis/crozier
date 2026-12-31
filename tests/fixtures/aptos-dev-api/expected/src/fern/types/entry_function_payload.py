

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .move_type_tag_id import MoveTypeTagId
from .move_value import MoveValue


class EntryFunctionPayload(UniversalBaseModel):
    type: str
    function: str = pydantic.Field()
    """
    Entry function id is string representation of a entry function defined on-chain.
    
    Format: `{address}::{module name}::{function name}`
    
    Both `module name` and `function name` are case-sensitive.
    """

    type_arguments: typing.List[MoveTypeTagId] = pydantic.Field()
    """
    Generic type arguments required by the entry function.
    """

    arguments: typing.List[MoveValue] = pydantic.Field()
    """
    The entry function arguments.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
