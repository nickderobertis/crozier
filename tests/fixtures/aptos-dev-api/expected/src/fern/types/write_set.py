

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event import Event
from .script import Script
from .write_set_change import WriteSetChange


class WriteSet_ScriptWriteSet(UniversalBaseModel):
    type: typing.Literal["script_write_set"] = "script_write_set"
    execute_as: str
    script: Script

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WriteSet_DirectWriteSet(UniversalBaseModel):
    type: typing.Literal["direct_write_set"] = "direct_write_set"
    changes: typing.List[WriteSetChange]
    events: typing.List[Event]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


WriteSet = typing_extensions.Annotated[
    typing.Union[WriteSet_ScriptWriteSet, WriteSet_DirectWriteSet], pydantic.Field(discriminator="type")
]
