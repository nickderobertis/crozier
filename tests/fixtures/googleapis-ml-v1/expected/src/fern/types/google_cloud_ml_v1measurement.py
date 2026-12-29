

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1measurement_metric import GoogleCloudMlV1MeasurementMetric


class GoogleCloudMlV1Measurement(UniversalBaseModel):
    """
    A message representing a measurement.
    """

    elapsed_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="elapsedTime"),
        pydantic.Field(
            alias="elapsedTime",
            description="Output only. Time that the trial has been running at the point of this measurement.",
        ),
    ] = None
    """
    Output only. Time that the trial has been running at the point of this measurement.
    """

    metrics: typing.Optional[typing.List[GoogleCloudMlV1MeasurementMetric]] = pydantic.Field(default=None)
    """
    Provides a list of metrics that act as inputs into the objective function.
    """

    step_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stepCount"),
        pydantic.Field(
            alias="stepCount",
            description="The number of steps a machine learning model has been trained for. Must be non-negative.",
        ),
    ] = None
    """
    The number of steps a machine learning model has been trained for. Must be non-negative.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
