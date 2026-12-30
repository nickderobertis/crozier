

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_annotations_mustang_sentiment_snippet_annotations_phrase_type import (
    RepositoryAnnotationsMustangSentimentSnippetAnnotationsPhraseType,
)


class RepositoryAnnotationsMustangSentimentSnippetAnnotations(UniversalBaseModel):
    """
    A conceptual structure for storing sentiment snippet information in mustang. Essentially an adaptation of PhraseAnnotationProperties from //repository/annotations/proto/annotations.proto.
    """

    deprecated_magnitude: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="deprecatedMagnitude"),
        pydantic.Field(alias="deprecatedMagnitude", description="Deprecated: use snippet_score instead"),
    ] = None
    """
    Deprecated: use snippet_score instead
    """

    deprecated_polarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="deprecatedPolarity"),
        pydantic.Field(alias="deprecatedPolarity", description="Deprecated: use snippet_score instead"),
    ] = None
    """
    Deprecated: use snippet_score instead
    """

    end: typing.Optional[int] = None
    is_truncated: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isTruncated"), pydantic.Field(alias="isTruncated")
    ] = None
    phrase_type: typing_extensions.Annotated[
        typing.Optional[RepositoryAnnotationsMustangSentimentSnippetAnnotationsPhraseType],
        FieldMetadata(alias="phraseType"),
        pydantic.Field(alias="phraseType"),
    ] = None
    snippet_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="snippetScore"), pydantic.Field(alias="snippetScore")
    ] = None
    snippet_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snippetText"),
        pydantic.Field(
            alias="snippetText",
            description="This protobuffer is serving double duty as both a Mustang attachment and the response proto that gets returned by Mustang in the WWWSnippetResponse's info MessageSet. When stored as an attachment, this field will always be empty. However, when returned with the WWWSnippetResponse, Mustang will print and store the actual sentiment snippet's text here.",
        ),
    ] = None
    """
    This protobuffer is serving double duty as both a Mustang attachment and the response proto that gets returned by Mustang in the WWWSnippetResponse's info MessageSet. When stored as an attachment, this field will always be empty. However, when returned with the WWWSnippetResponse, Mustang will print and store the actual sentiment snippet's text here.
    """

    start: typing.Optional[int] = pydantic.Field(default=None)
    """
    begin and end are token offsets.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
