

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1job_state import GoogleCloudMlV1JobState
from .google_cloud_ml_v1prediction_input import GoogleCloudMlV1PredictionInput
from .google_cloud_ml_v1prediction_output import GoogleCloudMlV1PredictionOutput
from .google_cloud_ml_v1training_input import GoogleCloudMlV1TrainingInput
from .google_cloud_ml_v1training_output import GoogleCloudMlV1TrainingOutput


class GoogleCloudMlV1Job(UniversalBaseModel):
    """
    Represents a training or prediction job.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Output only. When the job was created."),
    ] = None
    """
    Output only. When the job was created.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="Output only. When the job processing was completed."),
    ] = None
    """
    Output only. When the job processing was completed.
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
    `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a job from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform job updates in order to avoid race conditions: An `etag` is returned in the response to `GetJob`, and systems are expected to put that etag in the request to `UpdateJob` to ensure that their change will be applied to the same version of the job.
    """

    job_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobId"),
        pydantic.Field(alias="jobId", description="Required. The user-specified id of the job."),
    ] = None
    """
    Required. The user-specified id of the job.
    """

    job_position: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobPosition"),
        pydantic.Field(
            alias="jobPosition",
            description="Output only. It's only effect when the job is in QUEUED state. If it's positive, it indicates the job's position in the job scheduler. It's 0 when the job is already scheduled.",
        ),
    ] = None
    """
    Output only. It's only effect when the job is in QUEUED state. If it's positive, it indicates the job's position in the job scheduler. It's 0 when the job is already scheduled.
    """

    labels: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Optional. One or more labels that you can add, to organize your jobs. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels.
    """

    prediction_input: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1PredictionInput],
        FieldMetadata(alias="predictionInput"),
        pydantic.Field(alias="predictionInput", description="Input parameters to create a prediction job."),
    ] = None
    """
    Input parameters to create a prediction job.
    """

    prediction_output: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1PredictionOutput],
        FieldMetadata(alias="predictionOutput"),
        pydantic.Field(alias="predictionOutput", description="The current prediction job result."),
    ] = None
    """
    The current prediction job result.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="Output only. When the job processing was started."),
    ] = None
    """
    Output only. When the job processing was started.
    """

    state: typing.Optional[GoogleCloudMlV1JobState] = pydantic.Field(default=None)
    """
    Output only. The detailed state of a job.
    """

    training_input: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1TrainingInput],
        FieldMetadata(alias="trainingInput"),
        pydantic.Field(alias="trainingInput", description="Input parameters to create a training job."),
    ] = None
    """
    Input parameters to create a training job.
    """

    training_output: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1TrainingOutput],
        FieldMetadata(alias="trainingOutput"),
        pydantic.Field(alias="trainingOutput", description="The current training job result."),
    ] = None
    """
    The current training job result.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
