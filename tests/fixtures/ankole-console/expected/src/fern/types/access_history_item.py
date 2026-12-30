

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_value import JsonValue


class AccessHistoryItem(UniversalBaseModel):
    access_version: int
    action: str
    actor_uid: typing.Optional[str] = None
    details: typing.Optional[JsonValue] = None
    id: str
    inserted_at: str
    reason: str
    source: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
