

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .custom_user_create_sign_up_type import CustomUserCreateSignUpType


class CustomUserCreate(UniversalBaseModel):
    first_name: str
    last_name: str
    sign_up_type: typing.Optional[CustomUserCreateSignUpType] = None
    email: str
    id: typing.Optional[int] = None
    password: str
    is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Designates whether this user should be treated as active. Unselect this instead of deleting accounts.
    """

    marketing_consent_given: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Determines whether the user has agreed to receive marketing mails
    """

    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    key: typing.Optional[str] = None
    superuser: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
