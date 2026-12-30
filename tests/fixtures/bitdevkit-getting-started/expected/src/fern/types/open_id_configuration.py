

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OpenIdConfiguration(UniversalBaseModel):
    issuer: typing.Optional[str] = None
    authorization_endpoint: typing.Optional[str] = None
    token_endpoint: typing.Optional[str] = None
    userinfo_endpoint: typing.Optional[str] = None
    end_session_endpoint: typing.Optional[str] = None
    grant_types_supported: typing.Optional[typing.List[str]] = None
    response_types_supported: typing.Optional[typing.List[str]] = None
    response_modes_supported: typing.Optional[typing.List[str]] = None
    scopes_supported: typing.Optional[typing.List[str]] = None
    claims_supported: typing.Optional[typing.List[str]] = None
    token_endpoint_auth_methods_supported: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
