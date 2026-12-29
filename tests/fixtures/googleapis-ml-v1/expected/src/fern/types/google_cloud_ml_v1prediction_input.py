

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1prediction_input_data_format import GoogleCloudMlV1PredictionInputDataFormat
from .google_cloud_ml_v1prediction_input_output_data_format import GoogleCloudMlV1PredictionInputOutputDataFormat


class GoogleCloudMlV1PredictionInput(UniversalBaseModel):
    """
    Represents input parameters for a prediction job.
    """

    batch_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="batchSize"),
        pydantic.Field(
            alias="batchSize",
            description="Optional. Number of records per batch, defaults to 64. The service will buffer batch_size number of records in memory before invoking one Tensorflow prediction call internally. So take the record size and memory available into consideration when setting this parameter.",
        ),
    ] = None
    """
    Optional. Number of records per batch, defaults to 64. The service will buffer batch_size number of records in memory before invoking one Tensorflow prediction call internally. So take the record size and memory available into consideration when setting this parameter.
    """

    data_format: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1PredictionInputDataFormat],
        FieldMetadata(alias="dataFormat"),
        pydantic.Field(alias="dataFormat", description="Required. The format of the input data files."),
    ] = None
    """
    Required. The format of the input data files.
    """

    input_paths: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="inputPaths"),
        pydantic.Field(
            alias="inputPaths",
            description="Required. The Cloud Storage location of the input data files. May contain wildcards.",
        ),
    ] = None
    """
    Required. The Cloud Storage location of the input data files. May contain wildcards.
    """

    max_worker_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maxWorkerCount"),
        pydantic.Field(
            alias="maxWorkerCount",
            description="Optional. The maximum number of workers to be used for parallel processing. Defaults to 10 if not specified.",
        ),
    ] = None
    """
    Optional. The maximum number of workers to be used for parallel processing. Defaults to 10 if not specified.
    """

    model_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelName"),
        pydantic.Field(
            alias="modelName",
            description='Use this field if you want to use the default version for the specified model. The string must use the following format: `"projects/YOUR_PROJECT/models/YOUR_MODEL"`',
        ),
    ] = None
    """
    Use this field if you want to use the default version for the specified model. The string must use the following format: `"projects/YOUR_PROJECT/models/YOUR_MODEL"`
    """

    output_data_format: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1PredictionInputOutputDataFormat],
        FieldMetadata(alias="outputDataFormat"),
        pydantic.Field(
            alias="outputDataFormat", description="Optional. Format of the output data files, defaults to JSON."
        ),
    ] = None
    """
    Optional. Format of the output data files, defaults to JSON.
    """

    output_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="outputPath"),
        pydantic.Field(alias="outputPath", description="Required. The output Google Cloud Storage location."),
    ] = None
    """
    Required. The output Google Cloud Storage location.
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The Google Compute Engine region to run the prediction job in. See the available regions for AI Platform services.
    """

    runtime_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="runtimeVersion"),
        pydantic.Field(
            alias="runtimeVersion",
            description="Optional. The AI Platform runtime version to use for this batch prediction. If not set, AI Platform will pick the runtime version used during the CreateVersion request for this model version, or choose the latest stable version when model version information is not available such as when the model is specified by uri.",
        ),
    ] = None
    """
    Optional. The AI Platform runtime version to use for this batch prediction. If not set, AI Platform will pick the runtime version used during the CreateVersion request for this model version, or choose the latest stable version when model version information is not available such as when the model is specified by uri.
    """

    signature_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="signatureName"),
        pydantic.Field(
            alias="signatureName",
            description='Optional. The name of the signature defined in the SavedModel to use for this job. Please refer to [SavedModel](https://tensorflow.github.io/serving/serving_basic.html) for information about how to use signatures. Defaults to [DEFAULT_SERVING_SIGNATURE_DEF_KEY](https://www.tensorflow.org/api_docs/python/tf/saved_model/signature_constants) , which is "serving_default".',
        ),
    ] = None
    """
    Optional. The name of the signature defined in the SavedModel to use for this job. Please refer to [SavedModel](https://tensorflow.github.io/serving/serving_basic.html) for information about how to use signatures. Defaults to [DEFAULT_SERVING_SIGNATURE_DEF_KEY](https://www.tensorflow.org/api_docs/python/tf/saved_model/signature_constants) , which is "serving_default".
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    Use this field if you want to specify a Google Cloud Storage path for the model to use.
    """

    version_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionName"),
        pydantic.Field(
            alias="versionName",
            description='Use this field if you want to specify a version of the model to use. The string is formatted the same way as `model_version`, with the addition of the version information: `"projects/YOUR_PROJECT/models/YOUR_MODEL/versions/YOUR_VERSION"`',
        ),
    ] = None
    """
    Use this field if you want to specify a version of the model to use. The string is formatted the same way as `model_version`, with the addition of the version information: `"projects/YOUR_PROJECT/models/YOUR_MODEL/versions/YOUR_VERSION"`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
