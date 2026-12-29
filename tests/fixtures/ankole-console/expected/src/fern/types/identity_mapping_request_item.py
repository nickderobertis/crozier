

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_value import JsonValue


class IdentityMappingRequestItem(UniversalBaseModel):
    display_name: typing.Optional[str] = None
    email: typing.Optional[str] = None
    external_id: str
    first_seen_at: dt.datetime
    id: str
    last_seen_at: dt.datetime
    metadata: typing.Optional[JsonValue] = None
    mobile: typing.Optional[str] = None
    provider: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
