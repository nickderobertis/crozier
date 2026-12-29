

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TokenPair(UniversalBaseModel):
    """
    Used when user does not have MFA enabled or after successful MFA verification.
    Returns both access and refresh tokens for API authentication.
    """

    access_token: str = pydantic.Field()
    """
    The access_token is a short-lived token (e.g., 10 minutes) used for API authentication in the Authorization: Bearer <access_token> header.
    """

    refresh_token: str = pydantic.Field()
    """
    A long-lived JWT token used to refresh the access_token without requiring the user to authenticate again.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
