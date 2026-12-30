

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoYoutubeCommentsClassificationProtoSmartSuggestion(UniversalBaseModel):
    diversification_threshold: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="diversificationThreshold"),
        pydantic.Field(
            alias="diversificationThreshold",
            description="Diversification threshold used in prediction. Additional responses which are closer than the threshold to the already selected responses will be skipped.",
        ),
    ] = None
    """
    Diversification threshold used in prediction. Additional responses which are closer than the threshold to the already selected responses will be skipped.
    """

    likelihood_bias_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="likelihoodBiasWeight"),
        pydantic.Field(alias="likelihoodBiasWeight", description="Bias weight used in prediction."),
    ] = None
    """
    Bias weight used in prediction.
    """

    reply_content: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="replyContent"),
        pydantic.Field(
            alias="replyContent", description="Content of the reply snippet (could include emoji as well as text)."
        ),
    ] = None
    """
    Content of the reply snippet (could include emoji as well as text).
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Model score for the predicted reply snippet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
