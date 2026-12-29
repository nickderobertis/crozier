

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .check_failure_code import CheckFailureCode
from .check_stage_result import CheckStageResult
from .check_task_item_status import CheckTaskItemStatus


class CheckTaskItem(UniversalBaseModel):
    source_id: typing_extensions.Annotated[str, FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")]
    book_source_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookSourceUrl"), pydantic.Field(alias="bookSourceUrl")
    ] = None
    book_source_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookSourceName"), pydantic.Field(alias="bookSourceName")
    ] = None
    status: CheckTaskItemStatus
    failure_code: typing_extensions.Annotated[
        typing.Optional[CheckFailureCode], FieldMetadata(alias="failureCode"), pydantic.Field(alias="failureCode")
    ] = None
    failure_class: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="failureClass"),
        pydantic.Field(
            alias="failureClass",
            description="More specific internal diagnostic classification retained for audits and debug correlation.",
        ),
    ] = None
    """
    More specific internal diagnostic classification retained for audits and debug correlation.
    """

    message: typing.Optional[str] = None
    respond_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="respondTime"), pydantic.Field(alias="respondTime")
    ] = None
    keyword_used: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keywordUsed"), pydantic.Field(alias="keywordUsed")
    ] = None
    timeout_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="timeoutMs"), pydantic.Field(alias="timeoutMs")
    ] = None
    stages: typing.Optional[typing.List[CheckStageResult]] = None
    trace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="traceId"), pydantic.Field(alias="traceId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
