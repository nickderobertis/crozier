

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_structure_annotation_log_type import AssistantLogsStructureAnnotationLogType


class AssistantLogsStructureAnnotationLog(UniversalBaseModel):
    """
    Structure annotation mentioned in query.
    """

    raw_text_from_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawTextFromQuery"),
        pydantic.Field(
            alias="rawTextFromQuery",
            description='The raw text mentioning a structure from the query, such as "my house".',
        ),
    ] = None
    """
    The raw text mentioning a structure from the query, such as "my house".
    """

    type: typing.Optional[AssistantLogsStructureAnnotationLogType] = pydantic.Field(default=None)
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
