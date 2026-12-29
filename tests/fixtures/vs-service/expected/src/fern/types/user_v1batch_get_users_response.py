

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_v1user import UserV1User


class UserV1BatchGetUsersResponse(UniversalBaseModel):
    users: typing.Optional[typing.List[UserV1User]] = pydantic.Field(default=None)
    """
    Found users, in arbitrary order. Missing IDs are not represented.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
