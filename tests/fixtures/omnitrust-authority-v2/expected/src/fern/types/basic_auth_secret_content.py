

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BasicAuthSecretContent(UniversalBaseModel):
    """
    Secret representing Basic Authentication credentials
    """

    username: str = pydantic.Field()
    """
    Username for Basic Authentication
    """

    password: str = pydantic.Field()
    """
    Password for Basic Authentication
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
