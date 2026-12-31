

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom import Custom
from .id_read_only import IdReadOnly
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url


class Subscription(UniversalBaseModel):
    custom: typing.Optional[Custom] = None
    database_hold_time_h: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of hours this event is retained in the database. *Only use larger numbers if you know what you are doing.* A couple of hours is enough for most use cases.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional field to add some notes about this subscription.
    """

    events_url: typing.Optional[Url] = None
    id: typing.Optional[IdReadOnly] = None
    populate_events: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If set to `true`, resource references in an event (e.g. the location an item moved to) are resolved and populated with data instead of giving just an ID.
    """

    target_delivery_last_failure: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    If `target_url` is set or has been set before, and delivery to the target URL failed at least once, this contains debugging information about the nature of the most recent failure.
    """

    target_delivery_status: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    If `target_url` is set, `target_delivery_status.ok` will be `true` or `false` depending on whether events are being succesfully delivered. `target_delivery_status.since` indicates when t his status last changed.
    """

    target_retry: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Set to `true` if you want our server to retry if `target_url` is not giving back a `2xx` success code.
    """

    target_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Url to an external service that all applicable events are pushed to (webhook). Configure to `null` if you don't wish to use this (default).
    """

    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None
    topic_filter: typing.Optional[str] = pydantic.Field(default=None)
    """
    MQTT filter that is applied to all events. Allows you to select and filter events. See [Event filtering](https://intellifi.zendesk.com/hc/en-us/articles/360008791494) for more information
    """

    url: typing.Optional[Url] = None
    verify_target_certificate: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the `target_url` endpoint TLS certificate is verified to be valid.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
