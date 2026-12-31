

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_profile_update_mfa_type import UserProfileUpdateMfaType


class UserProfileUpdate(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    email: str
    date_format: typing_extensions.Annotated[str, FieldMetadata(alias="dateFormat"), pydantic.Field(alias="dateFormat")]
    timezone: str
    password: typing.Optional[str] = None
    old_password: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="oldPassword"), pydantic.Field(alias="oldPassword")
    ] = None
    mfa_type: typing_extensions.Annotated[
        typing.Optional[UserProfileUpdateMfaType], FieldMetadata(alias="mfaType"), pydantic.Field(alias="mfaType")
    ] = None
    phone: typing.Optional[str] = None
    mfa_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mfaCode"), pydantic.Field(alias="mfaCode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
