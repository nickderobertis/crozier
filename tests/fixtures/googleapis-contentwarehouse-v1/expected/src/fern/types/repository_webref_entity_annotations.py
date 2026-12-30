

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_annotation_debug_info import RepositoryWebrefAnnotationDebugInfo
from .repository_webref_detailed_entity_scores import RepositoryWebrefDetailedEntityScores
from .repository_webref_explained_range_info import RepositoryWebrefExplainedRangeInfo
from .repository_webref_segment_mentions import RepositoryWebrefSegmentMentions


class RepositoryWebrefEntityAnnotations(UniversalBaseModel):
    """
    All annotations for a given concept (in one document collection). Available tags: [10-15], [19-]
    """

    confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="confidenceScore"),
        pydantic.Field(
            alias="confidenceScore",
            description="The overall confidence that the entity is annotated somewhere in the document or query. For WebRef it is computed as a function of the mention confidences weighted by the importance of each mention, where for documents a mention is of greater importance if it occurs in the title, h1 or anchors. For QRef it is just the maximum of the confidence over all mentions. NOTE: You probably want to use the mention-level segment_mentions.mention.confidence_score field instead of this one.",
        ),
    ] = None
    """
    The overall confidence that the entity is annotated somewhere in the document or query. For WebRef it is computed as a function of the mention confidences weighted by the importance of each mention, where for documents a mention is of greater importance if it occurs in the title, h1 or anchors. For QRef it is just the maximum of the confidence over all mentions. NOTE: You probably want to use the mention-level segment_mentions.mention.confidence_score field instead of this one.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefAnnotationDebugInfo],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo"),
    ] = None
    detailed_entity_scores: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefDetailedEntityScores],
        FieldMetadata(alias="detailedEntityScores"),
        pydantic.Field(
            alias="detailedEntityScores",
            description="Additional information about how the entity relates to the page, for example whether it is a business entity which published the page.",
        ),
    ] = None
    """
    Additional information about how the entity relates to the page, for example whether it is a business entity which published the page.
    """

    explained_range_info: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefExplainedRangeInfo],
        FieldMetadata(alias="explainedRangeInfo"),
        pydantic.Field(
            alias="explainedRangeInfo",
            description="All ranges explained by the entity or any other entity it implies. Used in the context of partial query interpretation (go/partial-understanding).",
        ),
    ] = None
    """
    All ranges explained by the entity or any other entity it implies. Used in the context of partial query interpretation (go/partial-understanding).
    """

    is_implicit: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isImplicit"),
        pydantic.Field(
            alias="isImplicit",
            description="An entity is marked as implicit if there is no explicit mention of the entity in the content of the page. For instance, all mentions of the entity are in query, url and/or anchors; or the entity has only implicit content mentions.",
        ),
    ] = None
    """
    An entity is marked as implicit if there is no explicit mention of the entity in the content of the page. For instance, all mentions of the entity are in query, url and/or anchors; or the entity has only implicit content mentions.
    """

    is_resolution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isResolution"),
        pydantic.Field(
            alias="isResolution",
            description='True if the entity is an MDVC summary entity, i.e. it might not be mentioned directly on the query, but it is the product of resolving a set of explicit annotations. E.g. "2014 FIFA World Cup" can be the summary for the query: [soccer world cup in brazil] even though none of the names of the entity is mentioned on the query. Summary nodes can also be synthetic, i.e. have a /t/ mid, as they represent the intersection between a set of regular annotations. For more information, see http://go/mdvc-output.',
        ),
    ] = None
    """
    True if the entity is an MDVC summary entity, i.e. it might not be mentioned directly on the query, but it is the product of resolving a set of explicit annotations. E.g. "2014 FIFA World Cup" can be the summary for the query: [soccer world cup in brazil] even though none of the names of the entity is mentioned on the query. Summary nodes can also be synthetic, i.e. have a /t/ mid, as they represent the intersection between a set of regular annotations. For more information, see http://go/mdvc-output.
    """

    segment_mentions: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefSegmentMentions]],
        FieldMetadata(alias="segmentMentions"),
        pydantic.Field(
            alias="segmentMentions",
            description="All mentions of a given concept grouped by segments. For Webref, there are many different kinds of segment, such as content, title and anchors; while for QRef, there is only one segment called CONTENT. For QRef this field contains the primary output of the annotator, and for WebRef it together with topicality_score does.",
        ),
    ] = None
    """
    All mentions of a given concept grouped by segments. For Webref, there are many different kinds of segment, such as content, title and anchors; while for QRef, there is only one segment called CONTENT. For QRef this field contains the primary output of the annotator, and for WebRef it together with topicality_score does.
    """

    topicality_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="topicalityRank"),
        pydantic.Field(alias="topicalityRank", description="Rank of the entity when sorted by topicality score."),
    ] = None
    """
    Rank of the entity when sorted by topicality score.
    """

    topicality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="topicalityScore"),
        pydantic.Field(
            alias="topicalityScore",
            description='The WebRef topicality score of the entity for this document. This score indicates how related is the entity to the overall topic of the document. See https://goto.google.com/topicality-score for details. This field is not present in QRef output. Note that the topicality and the confidence score are orthogonal measures. It is possible that the annotator is absolutely sure that an entity is mentioned in a given range in the document, but this entity may be unrelated to the overall topic of the page (e.g. the entity "RSS" is mentioned in the footer of appleinsider.com). In this case the mention has a very high confidence score, but very low topicality score.',
        ),
    ] = None
    """
    The WebRef topicality score of the entity for this document. This score indicates how related is the entity to the overall topic of the document. See https://goto.google.com/topicality-score for details. This field is not present in QRef output. Note that the topicality and the confidence score are orthogonal measures. It is possible that the annotator is absolutely sure that an entity is mentioned in a given range in the document, but this entity may be unrelated to the overall topic of the page (e.g. the entity "RSS" is mentioned in the footer of appleinsider.com). In this case the mention has a very high confidence score, but very low topicality score.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
