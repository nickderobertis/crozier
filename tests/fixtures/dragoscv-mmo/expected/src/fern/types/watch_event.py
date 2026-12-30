

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .watch_event_kind import WatchEventKind


class WatchEvent(UniversalBaseModel):
    id: int
    folder: str
    kind: WatchEventKind
    filepath: str
    payload: typing.Optional[typing.Dict[str, typing.Any]] = None
    timestamp: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
