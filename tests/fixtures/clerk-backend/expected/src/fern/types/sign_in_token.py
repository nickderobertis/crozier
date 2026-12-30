

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sign_in_token_object import SignInTokenObject
from .sign_in_token_status import SignInTokenStatus


class SignInToken(UniversalBaseModel):
    object: SignInTokenObject
    id: str
    status: SignInTokenStatus
    user_id: str
    token: typing.Optional[str] = None
    url: typing.Optional[str] = None
    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation.
    """

    updated_at: int = pydantic.Field()
    """
    Unix timestamp of last update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
