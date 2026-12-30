

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .token_response_token_type import TokenResponseTokenType


class TokenResponse(UniversalBaseModel):
    access_token: str = pydantic.Field()
    """
    JWT access token
    """

    token_type: TokenResponseTokenType
    expires_in: int = pydantic.Field()
    """
    Token lifetime in seconds
    """

    refresh_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Token for obtaining a new access token
    """

    scope: typing.Optional[str] = pydantic.Field(default=None)
    """
    Space-delimited list of granted scopes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
