

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .safe_html_proto import SafeHtmlProto
from .spell_result_suggestion_type import SpellResultSuggestionType


class SpellResult(UniversalBaseModel):
    suggested_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="suggestedQuery"),
        pydantic.Field(alias="suggestedQuery", description="The suggested spelling of the query."),
    ] = None
    """
    The suggested spelling of the query.
    """

    suggested_query_html: typing_extensions.Annotated[
        typing.Optional[SafeHtmlProto],
        FieldMetadata(alias="suggestedQueryHtml"),
        pydantic.Field(
            alias="suggestedQueryHtml",
            description="The sanitized HTML representing the spell corrected query that can be used in the UI. This usually has language-specific tags to mark up parts of the query that are spell checked.",
        ),
    ] = None
    """
    The sanitized HTML representing the spell corrected query that can be used in the UI. This usually has language-specific tags to mark up parts of the query that are spell checked.
    """

    suggestion_type: typing_extensions.Annotated[
        typing.Optional[SpellResultSuggestionType],
        FieldMetadata(alias="suggestionType"),
        pydantic.Field(alias="suggestionType", description="Suggestion triggered for the current query."),
    ] = None
    """
    Suggestion triggered for the current query.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
