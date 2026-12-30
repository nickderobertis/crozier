

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lens_discovery_style_aesthetics_score_signals_version import LensDiscoveryStyleAestheticsScoreSignalsVersion


class LensDiscoveryStyleAestheticsScoreSignals(UniversalBaseModel):
    """
    Aesthetics score of a style image. Check http://go/styleai-indexing-g3doc#aesthetic-model for more details about the Style AI Aesthetics Model.
    """

    discretized_aesthetics_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedAestheticsScore"),
        pydantic.Field(
            alias="discretizedAestheticsScore", description="Aesthetics score discretized into range [0, 100]."
        ),
    ] = None
    """
    Aesthetics score discretized into range [0, 100].
    """

    version: typing.Optional[LensDiscoveryStyleAestheticsScoreSignalsVersion] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
