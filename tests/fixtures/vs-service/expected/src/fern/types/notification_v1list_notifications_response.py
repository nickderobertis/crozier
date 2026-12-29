

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .notification_v1notification import NotificationV1Notification


class NotificationV1ListNotificationsResponse(UniversalBaseModel):
    notifications: typing.Optional[typing.List[NotificationV1Notification]] = None
    next_page_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    A token to retrieve the next page of results. Empty if there are no more
     results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
