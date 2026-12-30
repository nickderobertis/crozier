

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TokenResponse(UniversalBaseModel):
    """
    Schema for authentication token response.

    Contains JWT tokens and metadata returned after successful authentication.

    Attributes:
        access_token: JWT access token for API authentication
        refresh_token: JWT refresh token for token renewal
        token_type: Token type (always "bearer")
        expires_in: Token expiration time in seconds
    """

    access_token: str = pydantic.Field()
    """
    JWT access token
    """

    refresh_token: str = pydantic.Field()
    """
    JWT refresh token
    """

    token_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Token type (always 'bearer')
    """

    expires_in: int = pydantic.Field()
    """
    Token expiration time in seconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
