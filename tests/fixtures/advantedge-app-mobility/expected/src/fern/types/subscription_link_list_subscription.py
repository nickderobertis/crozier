

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .subscription_type import SubscriptionType


class SubscriptionLinkListSubscription(UniversalBaseModel):
    href: str = pydantic.Field()
    """
    The URI referring to the subscription.
    """

    subscription_type: typing_extensions.Annotated[
        SubscriptionType, FieldMetadata(alias="subscriptionType"), pydantic.Field(alias="subscriptionType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
