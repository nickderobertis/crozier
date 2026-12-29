

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1operation_metadata_operation_type import GoogleCloudMlV1OperationMetadataOperationType
from .google_cloud_ml_v1version import GoogleCloudMlV1Version


class GoogleCloudMlV1OperationMetadata(UniversalBaseModel):
    """
    Represents the metadata of the long-running operation.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="The time the operation was submitted."),
    ] = None
    """
    The time the operation was submitted.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="The time operation processing completed."),
    ] = None
    """
    The time operation processing completed.
    """

    is_cancellation_requested: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCancellationRequested"),
        pydantic.Field(
            alias="isCancellationRequested",
            description="Indicates whether a request to cancel this operation has been made.",
        ),
    ] = None
    """
    Indicates whether a request to cancel this operation has been made.
    """

    labels: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The user labels, inherited from the model or the model version being operated on.
    """

    model_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelName"),
        pydantic.Field(alias="modelName", description="Contains the name of the model associated with the operation."),
    ] = None
    """
    Contains the name of the model associated with the operation.
    """

    operation_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1OperationMetadataOperationType],
        FieldMetadata(alias="operationType"),
        pydantic.Field(alias="operationType", description="The operation type."),
    ] = None
    """
    The operation type.
    """

    project_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="projectNumber"),
        pydantic.Field(alias="projectNumber", description="Contains the project number associated with the operation."),
    ] = None
    """
    Contains the project number associated with the operation.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="The time operation processing started."),
    ] = None
    """
    The time operation processing started.
    """

    version: typing.Optional[GoogleCloudMlV1Version] = pydantic.Field(default=None)
    """
    Contains the version associated with the operation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
