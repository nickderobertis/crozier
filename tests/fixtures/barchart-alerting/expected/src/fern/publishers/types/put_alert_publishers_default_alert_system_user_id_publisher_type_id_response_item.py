

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem(UniversalBaseModel):
    publisher_type_id: typing.Optional[int] = None
    transport: typing.Optional[str] = None
    provider: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    alert_system: typing.Optional[str] = None
    default_recipient: typing.Optional[str] = None
    allow_window_timezone: typing.Optional[str] = None
    allow_window_start: typing.Optional[str] = None
    allow_window_end: typing.Optional[str] = None
    active_alert_types: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
