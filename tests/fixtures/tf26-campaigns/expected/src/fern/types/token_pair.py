

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TokenPair(UniversalBaseModel):
    """
    What a successful signup, login or refresh returns.
    """

    access_token: str
    refresh_token: str
    token_type: typing.Optional[str] = None
    expires_in: int = pydantic.Field()
    """
    Access token lifetime, in seconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
