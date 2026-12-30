

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .configuration_valetudo_customizations import ConfigurationValetudoCustomizations


class ConfigurationValetudo(UniversalBaseModel):
    customizations: typing.Optional[ConfigurationValetudoCustomizations] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
