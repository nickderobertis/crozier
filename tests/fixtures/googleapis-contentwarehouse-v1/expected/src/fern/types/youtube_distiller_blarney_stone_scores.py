

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .youtube_distiller_model_score import YoutubeDistillerModelScore


class YoutubeDistillerBlarneyStoneScores(UniversalBaseModel):
    """
    Blarney Stone classification scores: go/blarneystone Next available ID: 6
    """

    family_safe_v1score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="familySafeV1Score"), pydantic.Field(alias="familySafeV1Score")
    ] = None
    mild_hate_harass_v1score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="mildHateHarassV1Score"),
        pydantic.Field(alias="mildHateHarassV1Score"),
    ] = None
    mild_hate_harass_v2score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="mildHateHarassV2Score"),
        pydantic.Field(alias="mildHateHarassV2Score"),
    ] = None
    model_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[YoutubeDistillerModelScore]],
        FieldMetadata(alias="modelScores"),
        pydantic.Field(
            alias="modelScores",
            description="The scores corresponds to each of the abe_models in /cns/yk-d/home/blarneystone/model0/config-2015-11-20.pbtxt",
        ),
    ] = None
    """
    The scores corresponds to each of the abe_models in /cns/yk-d/home/blarneystone/model0/config-2015-11-20.pbtxt
    """

    severe_hate_harass_v1score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="severeHateHarassV1Score"),
        pydantic.Field(alias="severeHateHarassV1Score"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
