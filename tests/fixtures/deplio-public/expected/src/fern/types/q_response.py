

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QResponse(UniversalBaseModel):
    id: str
    created_at: dt.datetime
    deleted_at: dt.datetime
    request_id: str
    status_code: int
    body: str
    headers: typing.Dict[str, str]
    response_time_ns: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
