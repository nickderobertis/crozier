

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_proxy_proxy_type import UserProxyProxyType


class UserProxy(UniversalBaseModel):
    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email of the user proxy.
    """

    id: str = pydantic.Field()
    """
    ID of the user proxy.
    """

    proxy_type: UserProxyProxyType = pydantic.Field()
    """
    Type of user proxy.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
