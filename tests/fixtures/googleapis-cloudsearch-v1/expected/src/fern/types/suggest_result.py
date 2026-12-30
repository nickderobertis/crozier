

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .people_suggestion import PeopleSuggestion
from .query_suggestion import QuerySuggestion
from .source import Source


class SuggestResult(UniversalBaseModel):
    """
    One suggestion result.
    """

    people_suggestion: typing_extensions.Annotated[
        typing.Optional[PeopleSuggestion],
        FieldMetadata(alias="peopleSuggestion"),
        pydantic.Field(
            alias="peopleSuggestion",
            description="This is present when the suggestion indicates a person. It contains more information about the person - like their email ID, name etc.",
        ),
    ] = None
    """
    This is present when the suggestion indicates a person. It contains more information about the person - like their email ID, name etc.
    """

    query_suggestion: typing_extensions.Annotated[
        typing.Optional[QuerySuggestion],
        FieldMetadata(alias="querySuggestion"),
        pydantic.Field(
            alias="querySuggestion",
            description="This field will be present if the suggested query is a word/phrase completion.",
        ),
    ] = None
    """
    This field will be present if the suggested query is a word/phrase completion.
    """

    source: typing.Optional[Source] = pydantic.Field(default=None)
    """
    The source of the suggestion.
    """

    suggested_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="suggestedQuery"),
        pydantic.Field(
            alias="suggestedQuery",
            description="The suggested query that will be used for search, when the user clicks on the suggestion",
        ),
    ] = None
    """
    The suggested query that will be used for search, when the user clicks on the suggestion
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
