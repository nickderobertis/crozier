

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_input_error_log_error_type import AssistantLogsInputErrorLogErrorType


class AssistantLogsInputErrorLog(UniversalBaseModel):
    error_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ] = None
    error_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsInputErrorLogErrorType],
        FieldMetadata(alias="errorType"),
        pydantic.Field(alias="errorType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
