

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConfigToml(UniversalBaseModel):
    """
    Raw config.toml content.
    """

    content: str = pydantic.Field()
    """
    Raw TOML content
    """

    path: str = pydantic.Field()
    """
    Path to config file
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
