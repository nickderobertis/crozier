

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .executing_user_type import ExecutingUserType


class ExecutingUser(UniversalBaseModel):
    """
    Executing user model
    """

    type: ExecutingUserType
    value: str = pydantic.Field()
    """
    The identifier of the executing user
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
