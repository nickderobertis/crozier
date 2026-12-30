

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_room_annotation_log_type import AssistantLogsRoomAnnotationLogType


class AssistantLogsRoomAnnotationLog(UniversalBaseModel):
    """
    Room annotation mentioned in query.
    """

    raw_text_from_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawTextFromQuery"),
        pydantic.Field(
            alias="rawTextFromQuery",
            description='The raw text mentioning a room from the query, such as "my living room".',
        ),
    ] = None
    """
    The raw text mentioning a room from the query, such as "my living room".
    """

    room_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="roomCount"),
        pydantic.Field(
            alias="roomCount",
            description="The number of rooms annotated, if there are multiple structures. They are guaranteed to have the same text_from_query and name due to exact matching.",
        ),
    ] = None
    """
    The number of rooms annotated, if there are multiple structures. They are guaranteed to have the same text_from_query and name due to exact matching.
    """

    type: typing.Optional[AssistantLogsRoomAnnotationLogType] = pydantic.Field(default=None)
    """
    The annotation type mentioned in the query.
    """

    user_defined_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userDefinedName"), pydantic.Field(alias="userDefinedName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
