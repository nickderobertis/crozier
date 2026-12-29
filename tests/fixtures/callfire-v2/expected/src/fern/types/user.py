

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .user_brand import UserBrand
from .user_music_on_hold import UserMusicOnHold
from .user_user_state import UserUserState


class User(UniversalBaseModel):
    """
    ~
    """

    account: typing.Optional["Account"] = None
    account_holder: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="accountHolder"),
        pydantic.Field(alias="accountHolder", description="~"),
    ] = None
    """
    ~
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId", description="~")
    ] = None
    """
    ~
    """

    active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    api_password_last_four: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiPasswordLastFour"),
        pydantic.Field(alias="apiPasswordLastFour", description="~"),
    ] = None
    """
    ~
    """

    brand: typing.Optional[UserBrand] = pydantic.Field(default=None)
    """
    ~
    """

    ccc_agent: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="cccAgent"), pydantic.Field(alias="cccAgent", description="~")
    ] = None
    """
    ~
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ~
    """

    date_of_birth: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateOfBirth"),
        pydantic.Field(alias="dateOfBirth", description="~"),
    ] = None
    """
    ~
    """

    disabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    first_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName", description="~")
    ] = None
    """
    ~
    """

    full_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fullName"), pydantic.Field(alias="fullName", description="~")
    ] = None
    """
    ~
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    industry_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="industryName"), pydantic.Field(alias="industryName", description="~")
    ] = None
    """
    ~
    """

    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName", description="~")
    ] = None
    """
    ~
    """

    music_on_hold: typing_extensions.Annotated[
        typing.Optional[UserMusicOnHold],
        FieldMetadata(alias="musicOnHold"),
        pydantic.Field(alias="musicOnHold", description="~"),
    ] = None
    """
    ~
    """

    notification_sound_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="notificationSoundEnabled"),
        pydantic.Field(alias="notificationSoundEnabled", description="~"),
    ] = None
    """
    ~
    """

    opt_in: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="optIn"), pydantic.Field(alias="optIn", description="~")
    ] = None
    """
    ~
    """

    opt_in_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="optInNumber"), pydantic.Field(alias="optInNumber", description="~")
    ] = None
    """
    ~
    """

    permissions: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    ~
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="phoneNumber"), pydantic.Field(alias="phoneNumber", description="~")
    ] = None
    """
    ~
    """

    phone_number_extension: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumberExtension"),
        pydantic.Field(alias="phoneNumberExtension", description="~"),
    ] = None
    """
    ~
    """

    phone_number_extension_delay_sec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="phoneNumberExtensionDelaySec"),
        pydantic.Field(alias="phoneNumberExtensionDelaySec", description="~"),
    ] = None
    """
    ~
    """

    phone_number_for_display: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumberForDisplay"),
        pydantic.Field(alias="phoneNumberForDisplay", description="~"),
    ] = None
    """
    ~
    """

    phone_number_verified: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="phoneNumberVerified"),
        pydantic.Field(alias="phoneNumberVerified", description="~"),
    ] = None
    """
    ~
    """

    profile_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="profileEmail"), pydantic.Field(alias="profileEmail", description="~")
    ] = None
    """
    ~
    """

    signup_complete: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="signupComplete"),
        pydantic.Field(alias="signupComplete", description="~"),
    ] = None
    """
    ~
    """

    soa_user: typing_extensions.Annotated[
        typing.Optional["User"], FieldMetadata(alias="soaUser"), pydantic.Field(alias="soaUser")
    ] = None
    team_seat: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="teamSeat"), pydantic.Field(alias="teamSeat", description="~")
    ] = None
    """
    ~
    """

    user_state: typing_extensions.Annotated[
        typing.Optional[UserUserState],
        FieldMetadata(alias="userState"),
        pydantic.Field(alias="userState", description="~"),
    ] = None
    """
    ~
    """

    user_state_pending: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="userStatePending"),
        pydantic.Field(alias="userStatePending", description="~"),
    ] = None
    """
    ~
    """

    visible: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .account import Account

update_forward_refs(User, Account=Account)
