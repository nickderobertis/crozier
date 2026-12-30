

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .http_method import HttpMethod
from .q_response import QResponse


class QRequestWithResponses(UniversalBaseModel):
    id: str
    created_at: dt.datetime
    deleted_at: dt.datetime
    team_id: str
    api_key_id: str
    destination: str
    method: HttpMethod
    body: str
    headers: typing.Dict[str, str]
    query_params: typing.Dict[str, typing.Any]
    responses: typing.List[QResponse]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
