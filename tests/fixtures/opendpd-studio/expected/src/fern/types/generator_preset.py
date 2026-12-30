

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .generator_config import GeneratorConfig
from .generator_preset_family import GeneratorPresetFamily


class GeneratorPreset(UniversalBaseModel):
    channel_count: typing.Optional[int] = None
    config: GeneratorConfig
    description: str
    family: GeneratorPresetFamily
    label: str
    numerology: typing.Optional[str] = None
    preset_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
