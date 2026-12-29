

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorization_detail import AuthorizationDetail


class AccessToken(UniversalBaseModel):
    access_token: str
    token_type: typing.Optional[str] = None
    expires_in: typing.Optional[float] = None
    refresh_token: typing.Optional[str] = None
    authorization_details: typing.List[AuthorizationDetail]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
