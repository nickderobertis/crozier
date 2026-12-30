

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1automated_stopping_config_decay_curve_automated_stopping_config import (
    GoogleCloudMlV1AutomatedStoppingConfigDecayCurveAutomatedStoppingConfig,
)
from .google_cloud_ml_v1automated_stopping_config_median_automated_stopping_config import (
    GoogleCloudMlV1AutomatedStoppingConfigMedianAutomatedStoppingConfig,
)


class GoogleCloudMlV1AutomatedStoppingConfig(UniversalBaseModel):
    """
    Configuration for Automated Early Stopping of Trials. If no implementation_config is set, automated early stopping will not be run.
    """

    decay_curve_stopping_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1AutomatedStoppingConfigDecayCurveAutomatedStoppingConfig],
        FieldMetadata(alias="decayCurveStoppingConfig"),
        pydantic.Field(alias="decayCurveStoppingConfig"),
    ] = None
    median_automated_stopping_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1AutomatedStoppingConfigMedianAutomatedStoppingConfig],
        FieldMetadata(alias="medianAutomatedStoppingConfig"),
        pydantic.Field(alias="medianAutomatedStoppingConfig"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
