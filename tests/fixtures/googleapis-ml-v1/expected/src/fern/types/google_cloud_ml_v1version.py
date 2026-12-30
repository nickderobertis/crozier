

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1accelerator_config import GoogleCloudMlV1AcceleratorConfig
from .google_cloud_ml_v1auto_scaling import GoogleCloudMlV1AutoScaling
from .google_cloud_ml_v1container_spec import GoogleCloudMlV1ContainerSpec
from .google_cloud_ml_v1explanation_config import GoogleCloudMlV1ExplanationConfig
from .google_cloud_ml_v1manual_scaling import GoogleCloudMlV1ManualScaling
from .google_cloud_ml_v1request_logging_config import GoogleCloudMlV1RequestLoggingConfig
from .google_cloud_ml_v1route_map import GoogleCloudMlV1RouteMap
from .google_cloud_ml_v1version_framework import GoogleCloudMlV1VersionFramework
from .google_cloud_ml_v1version_state import GoogleCloudMlV1VersionState


class GoogleCloudMlV1Version(UniversalBaseModel):
    """
    Represents a version of the model. Each version is a trained model deployed in the cloud, ready to handle prediction requests. A model can have multiple versions. You can get information about all of the versions of a given model by calling projects.models.versions.list.
    """

    accelerator_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1AcceleratorConfig],
        FieldMetadata(alias="acceleratorConfig"),
        pydantic.Field(
            alias="acceleratorConfig",
            description="Optional. Accelerator config for using GPUs for online prediction (beta). Only specify this field if you have specified a Compute Engine (N1) machine type in the `machineType` field. Learn more about [using GPUs for online prediction](/ml-engine/docs/machine-types-online-prediction#gpus).",
        ),
    ] = None
    """
    Optional. Accelerator config for using GPUs for online prediction (beta). Only specify this field if you have specified a Compute Engine (N1) machine type in the `machineType` field. Learn more about [using GPUs for online prediction](/ml-engine/docs/machine-types-online-prediction#gpus).
    """

    auto_scaling: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1AutoScaling],
        FieldMetadata(alias="autoScaling"),
        pydantic.Field(
            alias="autoScaling",
            description="Automatically scale the number of nodes used to serve the model in response to increases and decreases in traffic. Care should be taken to ramp up traffic according to the model's ability to scale or you will start seeing increases in latency and 429 response codes.",
        ),
    ] = None
    """
    Automatically scale the number of nodes used to serve the model in response to increases and decreases in traffic. Care should be taken to ramp up traffic according to the model's ability to scale or you will start seeing increases in latency and 429 response codes.
    """

    container: typing.Optional[GoogleCloudMlV1ContainerSpec] = pydantic.Field(default=None)
    """
    Optional. Specifies a custom container to use for serving predictions. If you specify this field, then `machineType` is required. If you specify this field, then `deploymentUri` is optional. If you specify this field, then you must not specify `runtimeVersion`, `packageUris`, `framework`, `pythonVersion`, or `predictionClass`.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Output only. The time the version was created."),
    ] = None
    """
    Output only. The time the version was created.
    """

    deployment_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deploymentUri"),
        pydantic.Field(
            alias="deploymentUri",
            description="The Cloud Storage URI of a directory containing trained model artifacts to be used to create the model version. See the [guide to deploying models](/ai-platform/prediction/docs/deploying-models) for more information. The total number of files under this directory must not exceed 1000. During projects.models.versions.create, AI Platform Prediction copies all files from the specified directory to a location managed by the service. From then on, AI Platform Prediction uses these copies of the model artifacts to serve predictions, not the original files in Cloud Storage, so this location is useful only as a historical record. If you specify container, then this field is optional. Otherwise, it is required. Learn [how to use this field with a custom container](/ai-platform/prediction/docs/custom-container-requirements#artifacts).",
        ),
    ] = None
    """
    The Cloud Storage URI of a directory containing trained model artifacts to be used to create the model version. See the [guide to deploying models](/ai-platform/prediction/docs/deploying-models) for more information. The total number of files under this directory must not exceed 1000. During projects.models.versions.create, AI Platform Prediction copies all files from the specified directory to a location managed by the service. From then on, AI Platform Prediction uses these copies of the model artifacts to serve predictions, not the original files in Cloud Storage, so this location is useful only as a historical record. If you specify container, then this field is optional. Otherwise, it is required. Learn [how to use this field with a custom container](/ai-platform/prediction/docs/custom-container-requirements#artifacts).
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. The description specified for the version when it was created.
    """

    error_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorMessage"),
        pydantic.Field(alias="errorMessage", description="Output only. The details of a failure or a cancellation."),
    ] = None
    """
    Output only. The details of a failure or a cancellation.
    """

    etag: typing.Optional[str] = pydantic.Field(default=None)
    """
    `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetVersion`, and systems are expected to put that etag in the request to `UpdateVersion` to ensure that their change will be applied to the model as intended.
    """

    explanation_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1ExplanationConfig],
        FieldMetadata(alias="explanationConfig"),
        pydantic.Field(
            alias="explanationConfig",
            description="Optional. Configures explainability features on the model's version. Some explanation features require additional metadata to be loaded as part of the model payload.",
        ),
    ] = None
    """
    Optional. Configures explainability features on the model's version. Some explanation features require additional metadata to be loaded as part of the model payload.
    """

    framework: typing.Optional[GoogleCloudMlV1VersionFramework] = pydantic.Field(default=None)
    """
    Optional. The machine learning framework AI Platform uses to train this version of the model. Valid values are `TENSORFLOW`, `SCIKIT_LEARN`, `XGBOOST`. If you do not specify a framework, AI Platform will analyze files in the deployment_uri to determine a framework. If you choose `SCIKIT_LEARN` or `XGBOOST`, you must also set the runtime version of the model to 1.4 or greater. Do **not** specify a framework if you're deploying a [custom prediction routine](/ai-platform/prediction/docs/custom-prediction-routines) or if you're using a [custom container](/ai-platform/prediction/docs/use-custom-container).
    """

    is_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDefault"),
        pydantic.Field(
            alias="isDefault",
            description="Output only. If true, this version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.methods.versions.setDefault.",
        ),
    ] = None
    """
    Output only. If true, this version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.methods.versions.setDefault.
    """

    labels: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Optional. One or more labels that you can add, to organize your model versions. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1* models.
    """

    last_migration_model_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastMigrationModelId"),
        pydantic.Field(
            alias="lastMigrationModelId",
            description="Output only. The [AI Platform (Unified) `Model`](https://cloud.google.com/ai-platform-unified/docs/reference/rest/v1beta1/projects.locations.models) ID for the last [model migration](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).",
        ),
    ] = None
    """
    Output only. The [AI Platform (Unified) `Model`](https://cloud.google.com/ai-platform-unified/docs/reference/rest/v1beta1/projects.locations.models) ID for the last [model migration](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).
    """

    last_migration_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastMigrationTime"),
        pydantic.Field(
            alias="lastMigrationTime",
            description="Output only. The last time this version was successfully [migrated to AI Platform (Unified)](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).",
        ),
    ] = None
    """
    Output only. The last time this version was successfully [migrated to AI Platform (Unified)](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).
    """

    last_use_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUseTime"),
        pydantic.Field(
            alias="lastUseTime", description="Output only. The time the version was last used for prediction."
        ),
    ] = None
    """
    Output only. The time the version was last used for prediction.
    """

    machine_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="machineType"),
        pydantic.Field(
            alias="machineType",
            description="Optional. The type of machine on which to serve the model. Currently only applies to online prediction service. To learn about valid values for this field, read [Choosing a machine type for online prediction](/ai-platform/prediction/docs/machine-types-online-prediction). If this field is not specified and you are using a [regional endpoint](/ai-platform/prediction/docs/regional-endpoints), then the machine type defaults to `n1-standard-2`. If this field is not specified and you are using the global endpoint (`ml.googleapis.com`), then the machine type defaults to `mls1-c1-m2`.",
        ),
    ] = None
    """
    Optional. The type of machine on which to serve the model. Currently only applies to online prediction service. To learn about valid values for this field, read [Choosing a machine type for online prediction](/ai-platform/prediction/docs/machine-types-online-prediction). If this field is not specified and you are using a [regional endpoint](/ai-platform/prediction/docs/regional-endpoints), then the machine type defaults to `n1-standard-2`. If this field is not specified and you are using the global endpoint (`ml.googleapis.com`), then the machine type defaults to `mls1-c1-m2`.
    """

    manual_scaling: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1ManualScaling],
        FieldMetadata(alias="manualScaling"),
        pydantic.Field(
            alias="manualScaling",
            description="Manually select the number of nodes to use for serving the model. You should generally use `auto_scaling` with an appropriate `min_nodes` instead, but this option is available if you want more predictable billing. Beware that latency and error rates will increase if the traffic exceeds that capability of the system to serve it based on the selected number of nodes.",
        ),
    ] = None
    """
    Manually select the number of nodes to use for serving the model. You should generally use `auto_scaling` with an appropriate `min_nodes` instead, but this option is available if you want more predictable billing. Beware that latency and error rates will increase if the traffic exceeds that capability of the system to serve it based on the selected number of nodes.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The name specified for the version when it was created. The version name must be unique within the model it is created in.
    """

    package_uris: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="packageUris"),
        pydantic.Field(
            alias="packageUris",
            description="Optional. Cloud Storage paths (`gs://…`) of packages for [custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines) or [scikit-learn pipelines with custom code](/ml-engine/docs/scikit/exporting-for-prediction#custom-pipeline-code). For a custom prediction routine, one of these packages must contain your Predictor class (see [`predictionClass`](#Version.FIELDS.prediction_class)). Additionally, include any dependencies used by your Predictor or scikit-learn pipeline uses that are not already included in your selected [runtime version](/ml-engine/docs/tensorflow/runtime-version-list). If you specify this field, you must also set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater.",
        ),
    ] = None
    """
    Optional. Cloud Storage paths (`gs://…`) of packages for [custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines) or [scikit-learn pipelines with custom code](/ml-engine/docs/scikit/exporting-for-prediction#custom-pipeline-code). For a custom prediction routine, one of these packages must contain your Predictor class (see [`predictionClass`](#Version.FIELDS.prediction_class)). Additionally, include any dependencies used by your Predictor or scikit-learn pipeline uses that are not already included in your selected [runtime version](/ml-engine/docs/tensorflow/runtime-version-list). If you specify this field, you must also set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater.
    """

    prediction_class: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="predictionClass"),
        pydantic.Field(
            alias="predictionClass",
            description='Optional. The fully qualified name (module_name.class_name) of a class that implements the Predictor interface described in this reference field. The module containing this class should be included in a package provided to the [`packageUris` field](#Version.FIELDS.package_uris). Specify this field if and only if you are deploying a [custom prediction routine (beta)](/ml-engine/docs/tensorflow/custom-prediction-routines). If you specify this field, you must set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater and you must set `machineType` to a [legacy (MLS1) machine type](/ml-engine/docs/machine-types-online-prediction). The following code sample provides the Predictor interface: class Predictor(object): """Interface for constructing custom predictors.""" def predict(self, instances, **kwargs): """Performs custom prediction. Instances are the decoded values from the request. They have already been deserialized from JSON. Args: instances: A list of prediction input instances. **kwargs: A dictionary of keyword args provided as additional fields on the predict request body. Returns: A list of outputs containing the prediction results. This list must be JSON serializable. """ raise NotImplementedError() @classmethod def from_path(cls, model_dir): """Creates an instance of Predictor using the given path. Loading of the predictor should be done in this method. Args: model_dir: The local directory that contains the exported model file along with any additional files uploaded when creating the version resource. Returns: An instance implementing this Predictor class. """ raise NotImplementedError() Learn more about [the Predictor interface and custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines).',
        ),
    ] = None
    """
    Optional. The fully qualified name (module_name.class_name) of a class that implements the Predictor interface described in this reference field. The module containing this class should be included in a package provided to the [`packageUris` field](#Version.FIELDS.package_uris). Specify this field if and only if you are deploying a [custom prediction routine (beta)](/ml-engine/docs/tensorflow/custom-prediction-routines). If you specify this field, you must set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater and you must set `machineType` to a [legacy (MLS1) machine type](/ml-engine/docs/machine-types-online-prediction). The following code sample provides the Predictor interface: class Predictor(object): \"""Interface for constructing custom predictors.\""" def predict(self, instances, **kwargs): \"""Performs custom prediction. Instances are the decoded values from the request. They have already been deserialized from JSON. Args: instances: A list of prediction input instances. **kwargs: A dictionary of keyword args provided as additional fields on the predict request body. Returns: A list of outputs containing the prediction results. This list must be JSON serializable. \""" raise NotImplementedError() @classmethod def from_path(cls, model_dir): \"""Creates an instance of Predictor using the given path. Loading of the predictor should be done in this method. Args: model_dir: The local directory that contains the exported model file along with any additional files uploaded when creating the version resource. Returns: An instance implementing this Predictor class. \""" raise NotImplementedError() Learn more about [the Predictor interface and custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines).
    """

    python_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pythonVersion"),
        pydantic.Field(
            alias="pythonVersion",
            description="Required. The version of Python used in prediction. The following Python versions are available: * Python '3.7' is available when `runtime_version` is set to '1.15' or later. * Python '3.5' is available when `runtime_version` is set to a version from '1.4' to '1.14'. * Python '2.7' is available when `runtime_version` is set to '1.15' or earlier. Read more about the Python versions available for [each runtime version](/ml-engine/docs/runtime-version-list).",
        ),
    ] = None
    """
    Required. The version of Python used in prediction. The following Python versions are available: * Python '3.7' is available when `runtime_version` is set to '1.15' or later. * Python '3.5' is available when `runtime_version` is set to a version from '1.4' to '1.14'. * Python '2.7' is available when `runtime_version` is set to '1.15' or earlier. Read more about the Python versions available for [each runtime version](/ml-engine/docs/runtime-version-list).
    """

    request_logging_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1RequestLoggingConfig],
        FieldMetadata(alias="requestLoggingConfig"),
        pydantic.Field(
            alias="requestLoggingConfig",
            description="Optional. *Only* specify this field in a projects.models.versions.patch request. Specifying it in a projects.models.versions.create request has no effect. Configures the request-response pair logging on predictions from this Version.",
        ),
    ] = None
    """
    Optional. *Only* specify this field in a projects.models.versions.patch request. Specifying it in a projects.models.versions.create request has no effect. Configures the request-response pair logging on predictions from this Version.
    """

    routes: typing.Optional[GoogleCloudMlV1RouteMap] = pydantic.Field(default=None)
    """
    Optional. Specifies paths on a custom container's HTTP server where AI Platform Prediction sends certain requests. If you specify this field, then you must also specify the `container` field. If you specify the `container` field and do not specify this field, it defaults to the following: ```json { "predict": "/v1/models/MODEL/versions/VERSION:predict", "health": "/v1/models/MODEL/versions/VERSION" } ``` See RouteMap for more details about these default values.
    """

    runtime_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="runtimeVersion"),
        pydantic.Field(
            alias="runtimeVersion",
            description="Required. The AI Platform runtime version to use for this deployment. For more information, see the [runtime version list](/ml-engine/docs/runtime-version-list) and [how to manage runtime versions](/ml-engine/docs/versioning).",
        ),
    ] = None
    """
    Required. The AI Platform runtime version to use for this deployment. For more information, see the [runtime version list](/ml-engine/docs/runtime-version-list) and [how to manage runtime versions](/ml-engine/docs/versioning).
    """

    service_account: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceAccount"),
        pydantic.Field(
            alias="serviceAccount",
            description="Optional. Specifies the service account for resource access control. If you specify this field, then you must also specify either the `containerSpec` or the `predictionClass` field. Learn more about [using a custom service account](/ai-platform/prediction/docs/custom-service-account).",
        ),
    ] = None
    """
    Optional. Specifies the service account for resource access control. If you specify this field, then you must also specify either the `containerSpec` or the `predictionClass` field. Learn more about [using a custom service account](/ai-platform/prediction/docs/custom-service-account).
    """

    state: typing.Optional[GoogleCloudMlV1VersionState] = pydantic.Field(default=None)
    """
    Output only. The state of a version.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
