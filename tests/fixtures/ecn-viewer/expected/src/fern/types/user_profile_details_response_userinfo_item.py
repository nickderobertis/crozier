

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserProfileDetailsResponseUserinfoItem(UniversalBaseModel):
    sub: typing.Optional[str] = None
    subscription_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="SubscriptionKey"), pydantic.Field(alias="SubscriptionKey")
    ] = None
    email_verified: typing.Optional[str] = None
    name: typing.Optional[str] = None
    preferred_username: typing.Optional[str] = None
    locale: typing.Optional[str] = None
    given_name: typing.Optional[str] = None
    family_name: typing.Optional[str] = None
    email: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
