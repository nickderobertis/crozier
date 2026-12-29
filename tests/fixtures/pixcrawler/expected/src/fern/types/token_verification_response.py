

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TokenVerificationResponse(UniversalBaseModel):
    """
    Schema for token verification response.

    Contains validation result and user information if token is valid.

    Attributes:
        valid: Whether the token is valid
        user: User information if token is valid
    """

    valid: bool = pydantic.Field()
    """
    Whether the token is valid
    """

    user: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    User information if token is valid
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
