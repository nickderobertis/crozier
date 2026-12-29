

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .link_type import LinkType
from .subscription_link_list_subscription import SubscriptionLinkListSubscription


class SubscriptionLinkListLinks(UniversalBaseModel):
    """
    List of hyperlinks related to the resource.
    """

    self_: typing_extensions.Annotated[
        LinkType, FieldMetadata(alias="self"), pydantic.Field(alias="self", description="URI of this resource.")
    ]
    """
    URI of this resource.
    """

    subscription: typing.Optional[typing.List[SubscriptionLinkListSubscription]] = pydantic.Field(default=None)
    """
    The service consumer’s subscriptions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
