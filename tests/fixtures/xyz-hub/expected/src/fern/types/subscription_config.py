

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .subscription_config_type import SubscriptionConfigType


class SubscriptionConfig(UniversalBaseModel):
    """
    The subscription configuration.
    """

    type: typing.Optional[SubscriptionConfigType] = pydantic.Field(default=None)
    """
    The type of subscribed notification.
    """

    params: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The additional parameters of the subscription config
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
