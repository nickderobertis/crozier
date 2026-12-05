

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_model import ConfigModel


class GlobalConfig(UniversalBaseModel):
    """
    Global configuration snapshot for frontend.
    """

    default_model: str = pydantic.Field()
    """
    Current default model key
    """

    default_thinking: bool = pydantic.Field()
    """
    Current default thinking mode
    """

    models: typing.List[ConfigModel] = pydantic.Field()
    """
    All configured models
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
