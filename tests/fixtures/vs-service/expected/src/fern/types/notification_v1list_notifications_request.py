

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NotificationV1ListNotificationsRequest(UniversalBaseModel):
    page_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of notifications to return. The service may return fewer
     than this value. If unspecified, at most 15 notifications will be returned.
     The maximum value is 15; values above 15 will be coerced to 15.
    """

    page_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    A token identifying a page of results the server should return.
    """

    order_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    The field to sort by, followed by direction (e.g., "created_at desc" or "state asc").
     Supported fields: "created_at", "state". If unspecified, defaults to "created_at desc".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
