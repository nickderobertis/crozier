

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .link import Link
from .user_subscription_with_links import UserSubscriptionWithLinks


class SubscriptionListResource(UniversalBaseModel):
    count: typing.Optional[int] = None
    total: typing.Optional[int] = None
    links: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, Link]], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    subscriptions: typing.Optional[typing.List[UserSubscriptionWithLinks]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
