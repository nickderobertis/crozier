

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_annotation_log_type import AssistantLogsDeviceAnnotationLogType


class AssistantLogsDeviceAnnotationLog(UniversalBaseModel):
    """
    Device annotation mention from query
    """

    raw_text_from_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawTextFromQuery"),
        pydantic.Field(
            alias="rawTextFromQuery", description='The raw text mentioning a device from the query, such as "any tv".'
        ),
    ] = None
    """
    The raw text mentioning a device from the query, such as "any tv".
    """

    type: typing.Optional[AssistantLogsDeviceAnnotationLogType] = pydantic.Field(default=None)
    """
    The annotation type mentioned in the query.
    """

    user_defined_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userDefinedName"),
        pydantic.Field(
            alias="userDefinedName", description='The matched device name set by the user, such as "big screen tv".'
        ),
    ] = None
    """
    The matched device name set by the user, such as "big screen tv".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
