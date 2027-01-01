

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .subscription_config import SubscriptionConfig
from .subscription_filters import SubscriptionFilters
from .subscription_status import SubscriptionStatus


class Subscription(UniversalBaseModel):
    """
    A subscription object that contains notification information.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The uniques identifier for the subscription.
    """

    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    The source for the subscribed notification (usually the space).
    """

    destination: typing.Optional[str] = pydantic.Field(default=None)
    """
    The destination for the subscribed notification.
    """

    config: typing.Optional[SubscriptionConfig] = None
    status: typing.Optional[SubscriptionStatus] = pydantic.Field(default=None)
    """
    The status of the subscription.
    """

    filter: typing.Optional[SubscriptionFilters] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
