

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_annotation_log import AssistantLogsDeviceAnnotationLog
from .assistant_logs_provider_annotation_log import AssistantLogsProviderAnnotationLog
from .assistant_logs_room_annotation_log import AssistantLogsRoomAnnotationLog
from .assistant_logs_structure_annotation_log import AssistantLogsStructureAnnotationLog


class AssistantLogsQueryAnnotationLog(UniversalBaseModel):
    """
    Log about the query requirements
    """

    device_annotation: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceAnnotationLog],
        FieldMetadata(alias="deviceAnnotation"),
        pydantic.Field(alias="deviceAnnotation", description="Deprecated, please use room_annotations."),
    ] = None
    """
    Deprecated, please use room_annotations.
    """

    device_annotations: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsDeviceAnnotationLog]],
        FieldMetadata(alias="deviceAnnotations"),
        pydantic.Field(alias="deviceAnnotations", description="Log the device annotations mentioned in the query."),
    ] = None
    """
    Log the device annotations mentioned in the query.
    """

    provider_annotation: typing_extensions.Annotated[
        typing.Optional[AssistantLogsProviderAnnotationLog],
        FieldMetadata(alias="providerAnnotation"),
        pydantic.Field(
            alias="providerAnnotation", description="Log the provider annotations annotated from the query."
        ),
    ] = None
    """
    Log the provider annotations annotated from the query.
    """

    room_annotation: typing_extensions.Annotated[
        typing.Optional[AssistantLogsRoomAnnotationLog],
        FieldMetadata(alias="roomAnnotation"),
        pydantic.Field(
            alias="roomAnnotation",
            description="TODO(b/171250187) Deprecates the optional RoomAnnotationLog and DeviceAnnotationLog. Deprecated, please use device_annotations.",
        ),
    ] = None
    """
    TODO(b/171250187) Deprecates the optional RoomAnnotationLog and DeviceAnnotationLog. Deprecated, please use device_annotations.
    """

    room_annotations: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsRoomAnnotationLog]],
        FieldMetadata(alias="roomAnnotations"),
        pydantic.Field(alias="roomAnnotations", description="Log the room annotations mentioned in the query."),
    ] = None
    """
    Log the room annotations mentioned in the query.
    """

    structure_annotations: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsStructureAnnotationLog]],
        FieldMetadata(alias="structureAnnotations"),
        pydantic.Field(
            alias="structureAnnotations", description="Log the structure annotations mentioned in the query."
        ),
    ] = None
    """
    Log the structure annotations mentioned in the query.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
