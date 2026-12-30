

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1HyperparameterOutputHyperparameterMetric(UniversalBaseModel):
    """
    An observed value of a metric.
    """

    objective_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="objectiveValue"),
        pydantic.Field(alias="objectiveValue", description="The objective value at this training step."),
    ] = None
    """
    The objective value at this training step.
    """

    training_step: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="trainingStep"),
        pydantic.Field(alias="trainingStep", description="The global training step for this metric."),
    ] = None
    """
    The global training step for this metric.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
