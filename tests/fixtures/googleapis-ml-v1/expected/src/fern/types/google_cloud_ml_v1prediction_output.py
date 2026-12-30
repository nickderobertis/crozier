

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1PredictionOutput(UniversalBaseModel):
    """
    Represents results of a prediction job.
    """

    error_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorCount"),
        pydantic.Field(alias="errorCount", description="The number of data instances which resulted in errors."),
    ] = None
    """
    The number of data instances which resulted in errors.
    """

    node_hours: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="nodeHours"),
        pydantic.Field(alias="nodeHours", description="Node hours used by the batch prediction job."),
    ] = None
    """
    Node hours used by the batch prediction job.
    """

    output_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="outputPath"),
        pydantic.Field(
            alias="outputPath",
            description="The output Google Cloud Storage location provided at the job creation time.",
        ),
    ] = None
    """
    The output Google Cloud Storage location provided at the job creation time.
    """

    prediction_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="predictionCount"),
        pydantic.Field(alias="predictionCount", description="The number of generated predictions."),
    ] = None
    """
    The number of generated predictions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
