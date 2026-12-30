

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_suggestions_support_display_target_support_target import (
    AssistantApiSuggestionsSupportDisplayTargetSupportTarget,
)


class AssistantApiSuggestionsSupportDisplayTargetSupport(UniversalBaseModel):
    executed_text_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="executedTextSupported"),
        pydantic.Field(
            alias="executedTextSupported",
            description="Whether the client can rewrite suggestion query text into executed text, if the latter is present for the display target.",
        ),
    ] = None
    """
    Whether the client can rewrite suggestion query text into executed text, if the latter is present for the display target.
    """

    header_text_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="headerTextSupported"),
        pydantic.Field(
            alias="headerTextSupported",
            description="Whether PresentationParams.header_text is supported for the display target.",
        ),
    ] = None
    """
    Whether PresentationParams.header_text is supported for the display target.
    """

    repress_impression_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="repressImpressionSupported"),
        pydantic.Field(
            alias="repressImpressionSupported",
            description="Whether Suggestion.repress_impression is supported. If not repressed suggestions are not returned.",
        ),
    ] = None
    """
    Whether Suggestion.repress_impression is supported. If not repressed suggestions are not returned.
    """

    target: typing.Optional[AssistantApiSuggestionsSupportDisplayTargetSupportTarget] = pydantic.Field(default=None)
    """
    Display target that is supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
