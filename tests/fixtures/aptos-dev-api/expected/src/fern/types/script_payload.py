

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .move_script import MoveScript
from .move_type_tag_id import MoveTypeTagId
from .move_value import MoveValue


class ScriptPayload(UniversalBaseModel):
    type: str
    code: MoveScript
    type_arguments: typing.List[MoveTypeTagId]
    arguments: typing.List[MoveValue]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
