

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_cast_assistant_setting_linking_result_cast_linking_status import (
    AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus,
)


class AssistantApiCastAssistantSettingLinkingResult(UniversalBaseModel):
    cast_linking_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus],
        FieldMetadata(alias="castLinkingStatus"),
        pydantic.Field(
            alias="castLinkingStatus",
            description="Cast linking status for ATV surfaces. This is derived from error messages returned from Cast Orchestration Server and will be used for data profiling only(go/katniss-settings-dashboard).",
        ),
    ] = None
    """
    Cast linking status for ATV surfaces. This is derived from error messages returned from Cast Orchestration Server and will be used for data profiling only(go/katniss-settings-dashboard).
    """

    truncated_error_msg: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="truncatedErrorMsg"),
        pydantic.Field(
            alias="truncatedErrorMsg", description="The error msg returned from COS, truncated in case it's too large."
        ),
    ] = None
    """
    The error msg returned from COS, truncated in case it's too large.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
