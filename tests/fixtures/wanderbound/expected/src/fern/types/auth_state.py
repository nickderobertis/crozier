

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auth_state_state import AuthStateState
from .user_public import UserPublic


class AuthState(UniversalBaseModel):
    state: AuthStateState
    user: typing.Optional[UserPublic] = None
    pending_first_name: typing.Optional[str] = None
    pending_picture: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
