

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchGenerativeTopicPredictionFeatures(UniversalBaseModel):
    """
    The inference result features coming from the prediction service that generates the topics.
    """

    ground_truth_topic: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groundTruthTopic"),
        pydantic.Field(
            alias="groundTruthTopic",
            description="This field is present if we already have a ground truth topic from the training data.",
        ),
    ] = None
    """
    This field is present if we already have a ground truth topic from the training data.
    """

    model_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelName"),
        pydantic.Field(alias="modelName", description="The name of the model where the predictions come from."),
    ] = None
    """
    The name of the model where the predictions come from.
    """

    predictions: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Inference results from the prediction service. Since we generally use beam search with beam_size > 1, this field is repeated to capture all the generated topic beams.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
