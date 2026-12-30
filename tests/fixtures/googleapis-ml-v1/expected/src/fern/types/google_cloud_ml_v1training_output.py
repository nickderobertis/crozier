

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1built_in_algorithm_output import GoogleCloudMlV1BuiltInAlgorithmOutput
from .google_cloud_ml_v1hyperparameter_output import GoogleCloudMlV1HyperparameterOutput


class GoogleCloudMlV1TrainingOutput(UniversalBaseModel):
    """
    Represents results of a training job. Output only.
    """

    built_in_algorithm_output: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1BuiltInAlgorithmOutput],
        FieldMetadata(alias="builtInAlgorithmOutput"),
        pydantic.Field(
            alias="builtInAlgorithmOutput",
            description="Details related to built-in algorithms jobs. Only set for built-in algorithms jobs.",
        ),
    ] = None
    """
    Details related to built-in algorithms jobs. Only set for built-in algorithms jobs.
    """

    completed_trial_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="completedTrialCount"),
        pydantic.Field(
            alias="completedTrialCount",
            description="The number of hyperparameter tuning trials that completed successfully. Only set for hyperparameter tuning jobs.",
        ),
    ] = None
    """
    The number of hyperparameter tuning trials that completed successfully. Only set for hyperparameter tuning jobs.
    """

    consumed_ml_units: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="consumedMLUnits"),
        pydantic.Field(alias="consumedMLUnits", description="The amount of ML units consumed by the job."),
    ] = None
    """
    The amount of ML units consumed by the job.
    """

    hyperparameter_metric_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hyperparameterMetricTag"),
        pydantic.Field(
            alias="hyperparameterMetricTag",
            description="The TensorFlow summary tag name used for optimizing hyperparameter tuning trials. See [`HyperparameterSpec.hyperparameterMetricTag`](#HyperparameterSpec.FIELDS.hyperparameter_metric_tag) for more information. Only set for hyperparameter tuning jobs.",
        ),
    ] = None
    """
    The TensorFlow summary tag name used for optimizing hyperparameter tuning trials. See [`HyperparameterSpec.hyperparameterMetricTag`](#HyperparameterSpec.FIELDS.hyperparameter_metric_tag) for more information. Only set for hyperparameter tuning jobs.
    """

    is_built_in_algorithm_job: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBuiltInAlgorithmJob"),
        pydantic.Field(alias="isBuiltInAlgorithmJob", description="Whether this job is a built-in Algorithm job."),
    ] = None
    """
    Whether this job is a built-in Algorithm job.
    """

    is_hyperparameter_tuning_job: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isHyperparameterTuningJob"),
        pydantic.Field(
            alias="isHyperparameterTuningJob", description="Whether this job is a hyperparameter tuning job."
        ),
    ] = None
    """
    Whether this job is a hyperparameter tuning job.
    """

    trials: typing.Optional[typing.List[GoogleCloudMlV1HyperparameterOutput]] = pydantic.Field(default=None)
    """
    Results for individual Hyperparameter trials. Only set for hyperparameter tuning jobs.
    """

    web_access_uris: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="webAccessUris"),
        pydantic.Field(
            alias="webAccessUris",
            description="Output only. URIs for accessing [interactive shells](https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell) (one URI for each training node). Only available if training_input.enable_web_access is `true`. The keys are names of each node in the training job; for example, `master-replica-0` for the master node, `worker-replica-0` for the first worker, and `ps-replica-0` for the first parameter server. The values are the URIs for each node's interactive shell.",
        ),
    ] = None
    """
    Output only. URIs for accessing [interactive shells](https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell) (one URI for each training node). Only available if training_input.enable_web_access is `true`. The keys are names of each node in the training job; for example, `master-replica-0` for the master node, `worker-replica-0` for the first worker, and `ps-replica-0` for the first parameter server. The values are the URIs for each node's interactive shell.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
