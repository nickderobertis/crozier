

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .login_response_token import LoginResponseToken


class LoginResponse(UniversalBaseModel):
    """
    login response
    """

    ok: typing.Optional[bool] = None
    token: typing.Optional[LoginResponseToken] = None
    userguid: typing.Optional[str] = None
    ask_password: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="askPassword"), pydantic.Field(alias="askPassword")
    ] = None
    shared_secret: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sharedSecret"), pydantic.Field(alias="sharedSecret")
    ] = None
    issuer: typing.Optional[str] = None
    label: typing.Optional[str] = None
    enrolled: typing.Optional[bool] = None
    f_2fa_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="2faEnabled"), pydantic.Field(alias="2faEnabled")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
