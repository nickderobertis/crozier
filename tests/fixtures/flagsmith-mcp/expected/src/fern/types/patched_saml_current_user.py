

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .patched_saml_current_user_sign_up_type import PatchedSamlCurrentUserSignUpType


class PatchedSamlCurrentUser(UniversalBaseModel):
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    sign_up_type: typing.Optional[PatchedSamlCurrentUserSignUpType] = None
    id: typing.Optional[int] = None
    email: typing.Optional[str] = None
    auth_type: typing.Optional[str] = None
    is_superuser: typing.Optional[bool] = None
    date_joined: typing.Optional[dt.datetime] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    pylon_email_signature: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
