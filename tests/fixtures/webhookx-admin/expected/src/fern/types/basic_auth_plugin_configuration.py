

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BasicAuthPluginConfiguration(UniversalBaseModel):
    """
    The basic auth plugin configuration
    """

    username: str = pydantic.Field()
    """
    The username used for Basic Authentication
    """

    password: str = pydantic.Field()
    """
    The password used for Basic Authentication
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
