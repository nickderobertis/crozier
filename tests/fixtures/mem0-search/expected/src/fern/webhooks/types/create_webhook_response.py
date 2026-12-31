

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreateWebhookResponse(UniversalBaseModel):
    webhook_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    url: typing.Optional[str] = None
    event_types: typing.Optional[typing.List[str]] = None
    is_active: typing.Optional[bool] = None
    project: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
