

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_dolphin_scoring_config_inference_method import (
    VideoContentSearchDolphinScoringConfigInferenceMethod,
)


class VideoContentSearchDolphinScoringConfig(UniversalBaseModel):
    descriptiveness_output_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="descriptivenessOutputKey"),
        pydantic.Field(alias="descriptivenessOutputKey", description="The output put keys for Dolphin PredictResponse"),
    ] = None
    """
    The output put keys for Dolphin PredictResponse
    """

    ensemble_model_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="ensembleModelNames"),
        pydantic.Field(
            alias="ensembleModelNames",
            description="If the dolphin model is an ensemble model (e.g. Video QnA model which consists of 4 teacher models), stores each individual model name.",
        ),
    ] = None
    """
    If the dolphin model is an ensemble model (e.g. Video QnA model which consists of 4 teacher models), stores each individual model name.
    """

    inference_batch_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="inferenceBatchSize"),
        pydantic.Field(
            alias="inferenceBatchSize",
            description="The inference batch size to use for inference methods that handle batching.",
        ),
    ] = None
    """
    The inference batch size to use for inference methods that handle batching.
    """

    inference_method: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchDolphinScoringConfigInferenceMethod],
        FieldMetadata(alias="inferenceMethod"),
        pydantic.Field(
            alias="inferenceMethod",
            description="The method to use for inference. This must be set or inference will fail.",
        ),
    ] = None
    """
    The method to use for inference. This must be set or inference will fail.
    """

    max_rpc_retries: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxRpcRetries"),
        pydantic.Field(alias="maxRpcRetries", description="Holds value of flag --max_rpc_retries."),
    ] = None
    """
    Holds value of flag --max_rpc_retries.
    """

    model_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelName"),
        pydantic.Field(
            alias="modelName",
            description="Model name used for ModelSpec in PredictRequest used in the PredictionService API.",
        ),
    ] = None
    """
    Model name used for ModelSpec in PredictRequest used in the PredictionService API.
    """

    model_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelPath"),
        pydantic.Field(
            alias="modelPath",
            description="Only used when using the bulk_inference API. See go/dolphin-models to learn about the different dolphin models.",
        ),
    ] = None
    """
    Only used when using the bulk_inference API. See go/dolphin-models to learn about the different dolphin models.
    """

    output_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="outputKey"),
        pydantic.Field(
            alias="outputKey",
            description="TODO(alexiaxu) To deprecate this field in the future Output key for Dolphin PredictResponse.",
        ),
    ] = None
    """
    TODO(alexiaxu) To deprecate this field in the future Output key for Dolphin PredictResponse.
    """

    rpc_deadline_seconds: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rpcDeadlineSeconds"),
        pydantic.Field(
            alias="rpcDeadlineSeconds", description="Holds value of flag --rpc_deadline (converted to seconds)."
        ),
    ] = None
    """
    Holds value of flag --rpc_deadline (converted to seconds).
    """

    service_bns: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceBns"),
        pydantic.Field(
            alias="serviceBns", description="Tensorflow inference BNS address when using PredictionService API."
        ),
    ] = None
    """
    Tensorflow inference BNS address when using PredictionService API.
    """

    usefulness_output_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="usefulnessOutputKey"), pydantic.Field(alias="usefulnessOutputKey")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
