

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .auth_mfa_factor import AuthMfaFactor


class AuthMfaFactorsResponse(UniversalBaseModel):
    all_: typing_extensions.Annotated[
        typing.List[AuthMfaFactor], FieldMetadata(alias="all"), pydantic.Field(alias="all")
    ]
    phone: typing.List[AuthMfaFactor]
    totp: typing.List[AuthMfaFactor]
    webauthn: typing.List[AuthMfaFactor]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
