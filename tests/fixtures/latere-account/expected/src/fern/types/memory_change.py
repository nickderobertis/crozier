

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memory_change_scope import MemoryChangeScope
from .memory_change_type import MemoryChangeType


class MemoryChange(UniversalBaseModel):
    body: typing.Optional[str] = None
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    project: typing.Optional[str] = pydantic.Field(default=None)
    """
    The project to move it to, with `scope` `project`.
    """

    scope: typing.Optional[MemoryChangeScope] = pydantic.Field(default=None)
    """
    Where to move the memory.
    """

    type: typing.Optional[MemoryChangeType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
