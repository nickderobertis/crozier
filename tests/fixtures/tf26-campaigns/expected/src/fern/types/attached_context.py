

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_location import ContextLocation


class AttachedContext(UniversalBaseModel):
    """
    A piece of the UI the user handed to the agent.

    Serialised by the browser at the moment of the click -- a table as a GFM
    table, a row as a key/value list, a selection as its text -- because what the
    user pointed at is what should travel, not whatever the page looks like by the
    time they press send.
    """

    id: typing.Optional[str] = None
    kind: typing.Optional[str] = None
    label: typing.Optional[str] = None
    body: typing.Optional[str] = None
    format: typing.Optional[str] = None
    location: typing.Optional[ContextLocation] = None
    count: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
