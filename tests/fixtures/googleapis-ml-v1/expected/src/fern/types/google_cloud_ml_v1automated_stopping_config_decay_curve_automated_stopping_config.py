

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1AutomatedStoppingConfigDecayCurveAutomatedStoppingConfig(UniversalBaseModel):
    use_elapsed_time: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useElapsedTime"),
        pydantic.Field(
            alias="useElapsedTime",
            description="If true, measurement.elapsed_time is used as the x-axis of each Trials Decay Curve. Otherwise, Measurement.steps will be used as the x-axis.",
        ),
    ] = None
    """
    If true, measurement.elapsed_time is used as the x-axis of each Trials Decay Curve. Otherwise, Measurement.steps will be used as the x-axis.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
