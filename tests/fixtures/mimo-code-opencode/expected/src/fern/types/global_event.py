

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .global_event_payload import GlobalEventPayload


class GlobalEvent(UniversalBaseModel):
    directory: str
    project: typing.Optional[str] = None
    workspace: typing.Optional[str] = None
    payload: GlobalEventPayload

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
