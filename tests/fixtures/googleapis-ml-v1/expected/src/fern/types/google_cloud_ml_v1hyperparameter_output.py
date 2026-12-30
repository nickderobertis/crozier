

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1built_in_algorithm_output import GoogleCloudMlV1BuiltInAlgorithmOutput
from .google_cloud_ml_v1hyperparameter_output_hyperparameter_metric import (
    GoogleCloudMlV1HyperparameterOutputHyperparameterMetric,
)
from .google_cloud_ml_v1hyperparameter_output_state import GoogleCloudMlV1HyperparameterOutputState


class GoogleCloudMlV1HyperparameterOutput(UniversalBaseModel):
    """
    Represents the result of a single hyperparameter tuning trial from a training job. The TrainingOutput object that is returned on successful completion of a training job with hyperparameter tuning includes a list of HyperparameterOutput objects, one for each successful trial.
    """

    all_metrics: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudMlV1HyperparameterOutputHyperparameterMetric]],
        FieldMetadata(alias="allMetrics"),
        pydantic.Field(
            alias="allMetrics",
            description="All recorded object metrics for this trial. This field is not currently populated.",
        ),
    ] = None
    """
    All recorded object metrics for this trial. This field is not currently populated.
    """

    built_in_algorithm_output: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1BuiltInAlgorithmOutput],
        FieldMetadata(alias="builtInAlgorithmOutput"),
        pydantic.Field(
            alias="builtInAlgorithmOutput",
            description="Details related to built-in algorithms jobs. Only set for trials of built-in algorithms jobs that have succeeded.",
        ),
    ] = None
    """
    Details related to built-in algorithms jobs. Only set for trials of built-in algorithms jobs that have succeeded.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="Output only. End time for the trial."),
    ] = None
    """
    Output only. End time for the trial.
    """

    final_metric: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1HyperparameterOutputHyperparameterMetric],
        FieldMetadata(alias="finalMetric"),
        pydantic.Field(alias="finalMetric", description="The final objective metric seen for this trial."),
    ] = None
    """
    The final objective metric seen for this trial.
    """

    hyperparameters: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The hyperparameters given to this trial.
    """

    is_trial_stopped_early: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTrialStoppedEarly"),
        pydantic.Field(alias="isTrialStoppedEarly", description="True if the trial is stopped early."),
    ] = None
    """
    True if the trial is stopped early.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="Output only. Start time for the trial."),
    ] = None
    """
    Output only. Start time for the trial.
    """

    state: typing.Optional[GoogleCloudMlV1HyperparameterOutputState] = pydantic.Field(default=None)
    """
    Output only. The detailed state of the trial.
    """

    trial_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="trialId"),
        pydantic.Field(alias="trialId", description="The trial id for these results."),
    ] = None
    """
    The trial id for these results.
    """

    web_access_uris: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="webAccessUris"),
        pydantic.Field(
            alias="webAccessUris",
            description="URIs for accessing [interactive shells](https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell) (one URI for each training node). Only available if this trial is part of a hyperparameter tuning job and the job's training_input.enable_web_access is `true`. The keys are names of each node in the training job; for example, `master-replica-0` for the master node, `worker-replica-0` for the first worker, and `ps-replica-0` for the first parameter server. The values are the URIs for each node's interactive shell.",
        ),
    ] = None
    """
    URIs for accessing [interactive shells](https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell) (one URI for each training node). Only available if this trial is part of a hyperparameter tuning job and the job's training_input.enable_web_access is `true`. The keys are names of each node in the training job; for example, `master-replica-0` for the master node, `worker-replica-0` for the first worker, and `ps-replica-0` for the first parameter server. The values are the URIs for each node's interactive shell.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
