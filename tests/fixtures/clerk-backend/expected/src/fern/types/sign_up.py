

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sign_up_object import SignUpObject
from .sign_up_status import SignUpStatus


class SignUp(UniversalBaseModel):
    object: SignUpObject
    id: str
    status: SignUpStatus
    required_fields: typing.Optional[typing.List[str]] = None
    optional_fields: typing.Optional[typing.List[str]] = None
    missing_fields: typing.Optional[typing.List[str]] = None
    unverified_fields: typing.Optional[typing.List[str]] = None
    verifications: typing.Optional[typing.Dict[str, typing.Any]] = None
    username: typing.Optional[str] = None
    email_address: typing.Optional[str] = None
    phone_number: typing.Optional[str] = None
    web3wallet: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="web3_wallet"), pydantic.Field(alias="web3_wallet")
    ] = None
    password_enabled: bool
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    unsafe_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    custom_action: bool
    external_id: typing.Optional[str] = None
    created_session_id: typing.Optional[str] = None
    created_user_id: typing.Optional[str] = None
    abandon_at: int
    external_account: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
