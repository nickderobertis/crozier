

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UsersGetOAuthAccessTokenResponseItem(UniversalBaseModel):
    external_account_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    External account ID
    """

    object: typing.Optional[str] = None
    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    The access token
    """

    provider: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the provider
    """

    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    label: typing.Optional[str] = None
    scopes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of scopes that the token is valid for.
    Only present for OAuth 2.0 tokens.
    """

    token_secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    The token secret. Only present for OAuth 1.0 tokens.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
