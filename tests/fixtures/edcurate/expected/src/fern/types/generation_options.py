

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .generation_options_difficulty import GenerationOptionsDifficulty
from .generation_options_quantity import GenerationOptionsQuantity


class GenerationOptions(UniversalBaseModel):
    """
    Optional parameters for artifact generation.
    """

    quantity: typing.Optional[GenerationOptionsQuantity] = None
    difficulty: typing.Optional[GenerationOptionsDifficulty] = None
    instructions: typing.Optional[str] = None
    language: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
