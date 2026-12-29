

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .email_address import EmailAddress
from .phone_number import PhoneNumber
from .saml_account import SamlAccount
from .schemas_passkey import SchemasPasskey
from .user_object import UserObject
from .web3wallet import Web3Wallet


class User(UniversalBaseModel):
    id: typing.Optional[str] = None
    object: typing.Optional[UserObject] = pydantic.Field(default=None)
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    external_id: typing.Optional[str] = None
    primary_email_address_id: typing.Optional[str] = None
    primary_phone_number_id: typing.Optional[str] = None
    primary_web3wallet_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primary_web3_wallet_id"),
        pydantic.Field(alias="primary_web3_wallet_id"),
    ] = None
    username: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    profile_image_url: typing.Optional[str] = None
    image_url: typing.Optional[str] = None
    has_image: typing.Optional[bool] = None
    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    unsafe_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    email_addresses: typing.Optional[typing.List[EmailAddress]] = None
    phone_numbers: typing.Optional[typing.List[PhoneNumber]] = None
    web3wallets: typing_extensions.Annotated[
        typing.Optional[typing.List[Web3Wallet]],
        FieldMetadata(alias="web3_wallets"),
        pydantic.Field(alias="web3_wallets"),
    ] = None
    passkeys: typing.Optional[typing.List[SchemasPasskey]] = None
    password_enabled: typing.Optional[bool] = None
    two_factor_enabled: typing.Optional[bool] = None
    totp_enabled: typing.Optional[bool] = None
    backup_code_enabled: typing.Optional[bool] = None
    external_accounts: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    saml_accounts: typing.Optional[typing.List[SamlAccount]] = None
    last_sign_in_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of last sign-in.
    """

    banned: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Flag to denote whether user is banned or not.
    """

    locked: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Flag to denote whether user is currently locked, i.e. restricted from signing in or not.
    """

    lockout_expires_in_seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of seconds remaining until the lockout period expires for a locked user. A null value for a locked user indicates that lockout never expires.
    """

    verification_attempts_remaining: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of verification attempts remaining until the user is locked. Null if account lockout is not enabled. Note: if a user is locked explicitly via the Backend API, they may still have verification attempts remaining.
    """

    updated_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of last update.
    """

    created_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of creation.
    """

    delete_self_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If enabled, user can delete themselves via FAPI.
    """

    create_organization_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If enabled, user can create organizations via FAPI.
    """

    last_active_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of the latest session activity, with day precision.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
