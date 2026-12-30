

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auth_user_role import AuthUserRole


class AuthUser(UniversalBaseModel):
    email: str
    role: typing.Optional[AuthUserRole] = pydantic.Field(default=None)
    """
    Vestigial — always 'owner'; removed next release
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
