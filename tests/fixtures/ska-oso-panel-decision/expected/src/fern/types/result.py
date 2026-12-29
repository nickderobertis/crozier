

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantity import Quantity
from .result_result import ResultResult
from .synthesized_beam_size import SynthesizedBeamSize


class Result(UniversalBaseModel):
    observation_set_ref: str = pydantic.Field()
    """
    Observation set related to the results
    """

    target_ref: str = pydantic.Field()
    """
    Target related to the results
    """

    result: ResultResult = pydantic.Field()
    """
    results specific to the observation/target combination
    """

    continuum_confusion_noise: Quantity = pydantic.Field()
    """
    continuum confusion noise
    """

    synthesized_beam_size: SynthesizedBeamSize = pydantic.Field()
    """
    synthesized beam size
    """

    spectral_confusion_noise: Quantity = pydantic.Field()
    """
    spectral confusion noise
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
