

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .activity_timestamps import ActivityTimestamps
from .authorization_all_of2 import AuthorizationAllOf2
from .authorization_status import AuthorizationStatus


class Authorization(AuthorizationStatus, AuthorizationAllOf2, ActivityTimestamps):
    """
    The authorized payment transaction.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
