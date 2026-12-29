

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LockoutPolicyRequest(UniversalBaseModel):
    active: bool
    max_attempts: int = pydantic.Field()
    """
    Maximum number of failed login attempts before lockout
    """

    blocking_period: int = pydantic.Field()
    """
    Blocking period in minutes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
