

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1automated_stopping_config import GoogleCloudMlV1AutomatedStoppingConfig
from .google_cloud_ml_v1study_config_algorithm import GoogleCloudMlV1StudyConfigAlgorithm
from .google_cloud_ml_v1study_config_metric_spec import GoogleCloudMlV1StudyConfigMetricSpec


class GoogleCloudMlV1StudyConfig(UniversalBaseModel):
    """
    Represents configuration of a study.
    """

    algorithm: typing.Optional[GoogleCloudMlV1StudyConfigAlgorithm] = pydantic.Field(default=None)
    """
    The search algorithm specified for the study.
    """

    automated_stopping_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1AutomatedStoppingConfig],
        FieldMetadata(alias="automatedStoppingConfig"),
        pydantic.Field(
            alias="automatedStoppingConfig", description="Configuration for automated stopping of unpromising Trials."
        ),
    ] = None
    """
    Configuration for automated stopping of unpromising Trials.
    """

    metrics: typing.Optional[typing.List[GoogleCloudMlV1StudyConfigMetricSpec]] = pydantic.Field(default=None)
    """
    Metric specs for the study.
    """

    parameters: typing.Optional[typing.List["GoogleCloudMlV1StudyConfigParameterSpec"]] = pydantic.Field(default=None)
    """
    Required. The set of parameters to tune.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .google_cloud_ml_v1study_config_parameter_spec import GoogleCloudMlV1StudyConfigParameterSpec

update_forward_refs(
    GoogleCloudMlV1StudyConfig, GoogleCloudMlV1StudyConfigParameterSpec=GoogleCloudMlV1StudyConfigParameterSpec
)
