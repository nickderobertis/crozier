

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TokenResponse(UniversalBaseModel):
    access_token: typing.Optional[str] = None
    refresh_token: typing.Optional[str] = None
    expires_in: typing.Optional[int] = None
    refresh_expires_in: typing.Optional[int] = None
    token_type: typing.Optional[str] = None
    id_token: typing.Optional[str] = None
    session_state: typing.Optional[str] = None
    scope: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
