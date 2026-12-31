

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event import Event
from .write_set_payload import WriteSetPayload


class GenesisTransactionAllOf(UniversalBaseModel):
    type: str
    events: typing.List[Event]
    payload: WriteSetPayload

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
