

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1study_config_parameter_spec_categorical_value_spec import (
    GoogleCloudMlV1StudyConfigParameterSpecCategoricalValueSpec,
)
from .google_cloud_ml_v1study_config_parameter_spec_discrete_value_spec import (
    GoogleCloudMlV1StudyConfigParameterSpecDiscreteValueSpec,
)
from .google_cloud_ml_v1study_config_parameter_spec_double_value_spec import (
    GoogleCloudMlV1StudyConfigParameterSpecDoubleValueSpec,
)
from .google_cloud_ml_v1study_config_parameter_spec_integer_value_spec import (
    GoogleCloudMlV1StudyConfigParameterSpecIntegerValueSpec,
)
from .google_cloud_ml_v1study_config_parameter_spec_matching_parent_categorical_value_spec import (
    GoogleCloudMlV1StudyConfigParameterSpecMatchingParentCategoricalValueSpec,
)
from .google_cloud_ml_v1study_config_parameter_spec_matching_parent_discrete_value_spec import (
    GoogleCloudMlV1StudyConfigParameterSpecMatchingParentDiscreteValueSpec,
)
from .google_cloud_ml_v1study_config_parameter_spec_matching_parent_int_value_spec import (
    GoogleCloudMlV1StudyConfigParameterSpecMatchingParentIntValueSpec,
)
from .google_cloud_ml_v1study_config_parameter_spec_scale_type import GoogleCloudMlV1StudyConfigParameterSpecScaleType
from .google_cloud_ml_v1study_config_parameter_spec_type import GoogleCloudMlV1StudyConfigParameterSpecType


class GoogleCloudMlV1StudyConfigParameterSpec(UniversalBaseModel):
    """
    Represents a single parameter to optimize.
    """

    categorical_value_spec: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecCategoricalValueSpec],
        FieldMetadata(alias="categoricalValueSpec"),
        pydantic.Field(alias="categoricalValueSpec", description="The value spec for a 'CATEGORICAL' parameter."),
    ] = None
    """
    The value spec for a 'CATEGORICAL' parameter.
    """

    child_parameter_specs: typing_extensions.Annotated[
        typing.Optional[typing.List["GoogleCloudMlV1StudyConfigParameterSpec"]],
        FieldMetadata(alias="childParameterSpecs"),
        pydantic.Field(
            alias="childParameterSpecs",
            description="A child node is active if the parameter's value matches the child node's matching_parent_values. If two items in child_parameter_specs have the same name, they must have disjoint matching_parent_values.",
        ),
    ] = None
    """
    A child node is active if the parameter's value matches the child node's matching_parent_values. If two items in child_parameter_specs have the same name, they must have disjoint matching_parent_values.
    """

    discrete_value_spec: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecDiscreteValueSpec],
        FieldMetadata(alias="discreteValueSpec"),
        pydantic.Field(alias="discreteValueSpec", description="The value spec for a 'DISCRETE' parameter."),
    ] = None
    """
    The value spec for a 'DISCRETE' parameter.
    """

    double_value_spec: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecDoubleValueSpec],
        FieldMetadata(alias="doubleValueSpec"),
        pydantic.Field(alias="doubleValueSpec", description="The value spec for a 'DOUBLE' parameter."),
    ] = None
    """
    The value spec for a 'DOUBLE' parameter.
    """

    integer_value_spec: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecIntegerValueSpec],
        FieldMetadata(alias="integerValueSpec"),
        pydantic.Field(alias="integerValueSpec", description="The value spec for an 'INTEGER' parameter."),
    ] = None
    """
    The value spec for an 'INTEGER' parameter.
    """

    parameter: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The parameter name must be unique amongst all ParameterSpecs.
    """

    parent_categorical_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecMatchingParentCategoricalValueSpec],
        FieldMetadata(alias="parentCategoricalValues"),
        pydantic.Field(alias="parentCategoricalValues"),
    ] = None
    parent_discrete_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecMatchingParentDiscreteValueSpec],
        FieldMetadata(alias="parentDiscreteValues"),
        pydantic.Field(alias="parentDiscreteValues"),
    ] = None
    parent_int_values: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecMatchingParentIntValueSpec],
        FieldMetadata(alias="parentIntValues"),
        pydantic.Field(alias="parentIntValues"),
    ] = None
    scale_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecScaleType],
        FieldMetadata(alias="scaleType"),
        pydantic.Field(
            alias="scaleType", description="How the parameter should be scaled. Leave unset for categorical parameters."
        ),
    ] = None
    """
    How the parameter should be scaled. Leave unset for categorical parameters.
    """

    type: typing.Optional[GoogleCloudMlV1StudyConfigParameterSpecType] = pydantic.Field(default=None)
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


update_forward_refs(GoogleCloudMlV1StudyConfigParameterSpec)
