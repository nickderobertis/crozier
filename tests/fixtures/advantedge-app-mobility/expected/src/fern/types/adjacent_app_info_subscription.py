

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .adjacent_app_info_subscription_filter_criteria import AdjacentAppInfoSubscriptionFilterCriteria
from .adjacent_app_info_subscription_links import AdjacentAppInfoSubscriptionLinks
from .subscription_type import SubscriptionType
from .time_stamp import TimeStamp
from .websock_notif_config import WebsockNotifConfig


class AdjacentAppInfoSubscription(UniversalBaseModel):
    links: typing_extensions.Annotated[
        typing.Optional[AdjacentAppInfoSubscriptionLinks], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    callback_reference: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="callbackReference"),
        pydantic.Field(
            alias="callbackReference",
            description="URI selected by the service consumer to receive notifications on the subscribed Application Mobility Service. This shall be included both in the request and in response.",
        ),
    ]
    """
    URI selected by the service consumer to receive notifications on the subscribed Application Mobility Service. This shall be included both in the request and in response.
    """

    request_test_notification: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="requestTestNotification"),
        pydantic.Field(
            alias="requestTestNotification",
            description="Shall be set to TRUE by the service consumer to request a test notification via HTTP on the callbackReference URI, specified in ETSI GS MEC 009, as described in clause 6.12a.",
        ),
    ] = None
    """
    Shall be set to TRUE by the service consumer to request a test notification via HTTP on the callbackReference URI, specified in ETSI GS MEC 009, as described in clause 6.12a.
    """

    websock_notif_config: typing_extensions.Annotated[
        typing.Optional[WebsockNotifConfig],
        FieldMetadata(alias="websockNotifConfig"),
        pydantic.Field(alias="websockNotifConfig"),
    ] = None
    expiry_deadline: typing_extensions.Annotated[
        typing.Optional[TimeStamp],
        FieldMetadata(alias="expiryDeadline"),
        pydantic.Field(
            alias="expiryDeadline", description="Identifies a boundary after which the subscription will expire."
        ),
    ] = None
    """
    Identifies a boundary after which the subscription will expire.
    """

    filter_criteria: typing_extensions.Annotated[
        AdjacentAppInfoSubscriptionFilterCriteria,
        FieldMetadata(alias="filterCriteria"),
        pydantic.Field(alias="filterCriteria"),
    ]
    subscription_type: typing_extensions.Annotated[
        SubscriptionType,
        FieldMetadata(alias="subscriptionType"),
        pydantic.Field(alias="subscriptionType", description='Shall be set to "AdjacentAppInfoSubscription".'),
    ]
    """
    Shall be set to "AdjacentAppInfoSubscription".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
