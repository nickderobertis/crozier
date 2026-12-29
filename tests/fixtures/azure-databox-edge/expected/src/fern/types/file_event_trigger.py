

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_trigger_properties import FileTriggerProperties
from .trigger_kind import TriggerKind


class FileEventTrigger(UniversalBaseModel):
    """
    Trigger details.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path ID that uniquely identifies the object.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The object name.
    """

    properties: FileTriggerProperties
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The hierarchical type of the object.
    """

    kind: TriggerKind = pydantic.Field()
    """
    Trigger Kind.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
