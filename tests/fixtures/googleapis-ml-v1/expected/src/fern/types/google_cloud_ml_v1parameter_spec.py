

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1parameter_spec_scale_type import GoogleCloudMlV1ParameterSpecScaleType
from .google_cloud_ml_v1parameter_spec_type import GoogleCloudMlV1ParameterSpecType


class GoogleCloudMlV1ParameterSpec(UniversalBaseModel):
    """
    Represents a single hyperparameter to optimize.
    """

    categorical_values: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="categoricalValues"),
        pydantic.Field(
            alias="categoricalValues", description="Required if type is `CATEGORICAL`. The list of possible categories."
        ),
    ] = None
    """
    Required if type is `CATEGORICAL`. The list of possible categories.
    """

    discrete_values: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="discreteValues"),
        pydantic.Field(
            alias="discreteValues",
            description="Required if type is `DISCRETE`. A list of feasible points. The list should be in strictly increasing order. For instance, this parameter might have possible settings of 1.5, 2.5, and 4.0. This list should not contain more than 1,000 values.",
        ),
    ] = None
    """
    Required if type is `DISCRETE`. A list of feasible points. The list should be in strictly increasing order. For instance, this parameter might have possible settings of 1.5, 2.5, and 4.0. This list should not contain more than 1,000 values.
    """

    max_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxValue"),
        pydantic.Field(
            alias="maxValue",
            description="Required if type is `DOUBLE` or `INTEGER`. This field should be unset if type is `CATEGORICAL`. This value should be integers if type is `INTEGER`.",
        ),
    ] = None
    """
    Required if type is `DOUBLE` or `INTEGER`. This field should be unset if type is `CATEGORICAL`. This value should be integers if type is `INTEGER`.
    """

    min_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minValue"),
        pydantic.Field(
            alias="minValue",
            description="Required if type is `DOUBLE` or `INTEGER`. This field should be unset if type is `CATEGORICAL`. This value should be integers if type is INTEGER.",
        ),
    ] = None
    """
    Required if type is `DOUBLE` or `INTEGER`. This field should be unset if type is `CATEGORICAL`. This value should be integers if type is INTEGER.
    """

    parameter_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="parameterName"),
        pydantic.Field(
            alias="parameterName",
            description='Required. The parameter name must be unique amongst all ParameterConfigs in a HyperparameterSpec message. E.g., "learning_rate".',
        ),
    ] = None
    """
    Required. The parameter name must be unique amongst all ParameterConfigs in a HyperparameterSpec message. E.g., "learning_rate".
    """

    scale_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1ParameterSpecScaleType],
        FieldMetadata(alias="scaleType"),
        pydantic.Field(
            alias="scaleType",
            description="Optional. How the parameter should be scaled to the hypercube. Leave unset for categorical parameters. Some kind of scaling is strongly recommended for real or integral parameters (e.g., `UNIT_LINEAR_SCALE`).",
        ),
    ] = None
    """
    Optional. How the parameter should be scaled to the hypercube. Leave unset for categorical parameters. Some kind of scaling is strongly recommended for real or integral parameters (e.g., `UNIT_LINEAR_SCALE`).
    """

    type: typing.Optional[GoogleCloudMlV1ParameterSpecType] = pydantic.Field(default=None)
    """
    Required. The type of the parameter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
