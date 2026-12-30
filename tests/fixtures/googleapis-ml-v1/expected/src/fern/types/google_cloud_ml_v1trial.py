

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1measurement import GoogleCloudMlV1Measurement
from .google_cloud_ml_v1trial_parameter import GoogleCloudMlV1TrialParameter
from .google_cloud_ml_v1trial_state import GoogleCloudMlV1TrialState


class GoogleCloudMlV1Trial(UniversalBaseModel):
    """
    A message representing a trial.
    """

    client_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientId"),
        pydantic.Field(
            alias="clientId",
            description="Output only. The identifier of the client that originally requested this trial.",
        ),
    ] = None
    """
    Output only. The identifier of the client that originally requested this trial.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTime"),
        pydantic.Field(
            alias="endTime", description="Output only. Time at which the trial's status changed to COMPLETED."
        ),
    ] = None
    """
    Output only. Time at which the trial's status changed to COMPLETED.
    """

    final_measurement: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1Measurement],
        FieldMetadata(alias="finalMeasurement"),
        pydantic.Field(alias="finalMeasurement", description="The final measurement containing the objective value."),
    ] = None
    """
    The final measurement containing the objective value.
    """

    infeasible_reason: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="infeasibleReason"),
        pydantic.Field(
            alias="infeasibleReason",
            description="Output only. A human readable string describing why the trial is infeasible. This should only be set if trial_infeasible is true.",
        ),
    ] = None
    """
    Output only. A human readable string describing why the trial is infeasible. This should only be set if trial_infeasible is true.
    """

    measurements: typing.Optional[typing.List[GoogleCloudMlV1Measurement]] = pydantic.Field(default=None)
    """
    A list of measurements that are strictly lexicographically ordered by their induced tuples (steps, elapsed_time). These are used for early stopping computations.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Output only. Name of the trial assigned by the service.
    """

    parameters: typing.Optional[typing.List[GoogleCloudMlV1TrialParameter]] = pydantic.Field(default=None)
    """
    The parameters of the trial.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="Output only. Time at which the trial was started."),
    ] = None
    """
    Output only. Time at which the trial was started.
    """

    state: typing.Optional[GoogleCloudMlV1TrialState] = pydantic.Field(default=None)
    """
    The detailed state of a trial.
    """

    trial_infeasible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="trialInfeasible"),
        pydantic.Field(
            alias="trialInfeasible",
            description="Output only. If true, the parameters in this trial are not attempted again.",
        ),
    ] = None
    """
    Output only. If true, the parameters in this trial are not attempted again.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
