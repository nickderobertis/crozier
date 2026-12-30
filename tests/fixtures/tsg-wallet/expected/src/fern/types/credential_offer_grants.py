

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .authorization_code import AuthorizationCode
from .pre_authorized_code_grant import PreAuthorizedCodeGrant


class CredentialOfferGrants(UniversalBaseModel):
    urn_ietf_params_oauth_grant_type_pre_authorized_code: typing_extensions.Annotated[
        typing.Optional[PreAuthorizedCodeGrant],
        FieldMetadata(alias="urn:ietf:params:oauth:grant-type:pre-authorized_code"),
        pydantic.Field(alias="urn:ietf:params:oauth:grant-type:pre-authorized_code"),
    ] = None
    authorization_code: typing.Optional[AuthorizationCode] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
