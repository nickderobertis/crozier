

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1hyperparameter_spec_algorithm import GoogleCloudMlV1HyperparameterSpecAlgorithm
from .google_cloud_ml_v1hyperparameter_spec_goal import GoogleCloudMlV1HyperparameterSpecGoal
from .google_cloud_ml_v1parameter_spec import GoogleCloudMlV1ParameterSpec


class GoogleCloudMlV1HyperparameterSpec(UniversalBaseModel):
    """
    Represents a set of hyperparameters to optimize.
    """

    algorithm: typing.Optional[GoogleCloudMlV1HyperparameterSpecAlgorithm] = pydantic.Field(default=None)
    """
    Optional. The search algorithm specified for the hyperparameter tuning job. Uses the default AI Platform hyperparameter tuning algorithm if unspecified.
    """

    enable_trial_early_stopping: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableTrialEarlyStopping"),
        pydantic.Field(
            alias="enableTrialEarlyStopping",
            description="Optional. Indicates if the hyperparameter tuning job enables auto trial early stopping.",
        ),
    ] = None
    """
    Optional. Indicates if the hyperparameter tuning job enables auto trial early stopping.
    """

    goal: typing.Optional[GoogleCloudMlV1HyperparameterSpecGoal] = pydantic.Field(default=None)
    """
    Required. The type of goal to use for tuning. Available types are `MAXIMIZE` and `MINIMIZE`. Defaults to `MAXIMIZE`.
    """

    hyperparameter_metric_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hyperparameterMetricTag"),
        pydantic.Field(
            alias="hyperparameterMetricTag",
            description='Optional. The TensorFlow summary tag name to use for optimizing trials. For current versions of TensorFlow, this tag name should exactly match what is shown in TensorBoard, including all scopes. For versions of TensorFlow prior to 0.12, this should be only the tag passed to tf.Summary. By default, "training/hptuning/metric" will be used.',
        ),
    ] = None
    """
    Optional. The TensorFlow summary tag name to use for optimizing trials. For current versions of TensorFlow, this tag name should exactly match what is shown in TensorBoard, including all scopes. For versions of TensorFlow prior to 0.12, this should be only the tag passed to tf.Summary. By default, "training/hptuning/metric" will be used.
    """

    max_failed_trials: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxFailedTrials"),
        pydantic.Field(
            alias="maxFailedTrials",
            description="Optional. The number of failed trials that need to be seen before failing the hyperparameter tuning job. You can specify this field to override the default failing criteria for AI Platform hyperparameter tuning jobs. Defaults to zero, which means the service decides when a hyperparameter job should fail.",
        ),
    ] = None
    """
    Optional. The number of failed trials that need to be seen before failing the hyperparameter tuning job. You can specify this field to override the default failing criteria for AI Platform hyperparameter tuning jobs. Defaults to zero, which means the service decides when a hyperparameter job should fail.
    """

    max_parallel_trials: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxParallelTrials"),
        pydantic.Field(
            alias="maxParallelTrials",
            description="Optional. The number of training trials to run concurrently. You can reduce the time it takes to perform hyperparameter tuning by adding trials in parallel. However, each trail only benefits from the information gained in completed trials. That means that a trial does not get access to the results of trials running at the same time, which could reduce the quality of the overall optimization. Each trial will use the same scale tier and machine types. Defaults to one.",
        ),
    ] = None
    """
    Optional. The number of training trials to run concurrently. You can reduce the time it takes to perform hyperparameter tuning by adding trials in parallel. However, each trail only benefits from the information gained in completed trials. That means that a trial does not get access to the results of trials running at the same time, which could reduce the quality of the overall optimization. Each trial will use the same scale tier and machine types. Defaults to one.
    """

    max_trials: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxTrials"),
        pydantic.Field(
            alias="maxTrials",
            description="Optional. How many training trials should be attempted to optimize the specified hyperparameters. Defaults to one.",
        ),
    ] = None
    """
    Optional. How many training trials should be attempted to optimize the specified hyperparameters. Defaults to one.
    """

    params: typing.Optional[typing.List[GoogleCloudMlV1ParameterSpec]] = pydantic.Field(default=None)
    """
    Required. The set of parameters to tune.
    """

    resume_previous_job_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resumePreviousJobId"),
        pydantic.Field(
            alias="resumePreviousJobId",
            description="Optional. The prior hyperparameter tuning job id that users hope to continue with. The job id will be used to find the corresponding vizier study guid and resume the study.",
        ),
    ] = None
    """
    Optional. The prior hyperparameter tuning job id that users hope to continue with. The job id will be used to find the corresponding vizier study guid and resume the study.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
