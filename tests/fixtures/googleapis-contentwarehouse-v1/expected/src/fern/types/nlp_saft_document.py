

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_saft_annotated_phrase import NlpSaftAnnotatedPhrase
from .nlp_saft_constituency_node import NlpSaftConstituencyNode
from .nlp_saft_document_topic import NlpSaftDocumentTopic
from .nlp_saft_entity import NlpSaftEntity
from .nlp_saft_hyperlink import NlpSaftHyperlink
from .nlp_saft_labeled_spans import NlpSaftLabeledSpans
from .nlp_saft_measure import NlpSaftMeasure
from .nlp_saft_relation import NlpSaftRelation
from .nlp_saft_semantic_node import NlpSaftSemanticNode
from .nlp_saft_token import NlpSaftToken
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftDocument(UniversalBaseModel):
    """
    A document contains the raw text contents of the document as well as an analysis. The document can be split into tokens which can contain information about POS tags and dependency relations. The document can also contain entities and mentions of these entities in the document. Next available id: 36
    """

    annotated_phrase: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSaftAnnotatedPhrase]],
        FieldMetadata(alias="annotatedPhrase"),
        pydantic.Field(
            alias="annotatedPhrase",
            description="Annotated phrases in the document that are not semantically well-defined mentions of entities.",
        ),
    ] = None
    """
    Annotated phrases in the document that are not semantically well-defined mentions of entities.
    """

    annotations: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Generic annotations.
    """

    author: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Document author(s).
    """

    byline_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bylineDate"),
        pydantic.Field(
            alias="bylineDate",
            description="Document's byline date, if available: this is the date that will be shown in the snippets in web search results. It is stored as the number of seconds since epoch. See segindexer/compositedoc.proto",
        ),
    ] = None
    """
    Document's byline date, if available: this is the date that will be shown in the snippets in web search results. It is stored as the number of seconds since epoch. See segindexer/compositedoc.proto
    """

    constituency_node: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSaftConstituencyNode]],
        FieldMetadata(alias="constituencyNode"),
        pydantic.Field(
            alias="constituencyNode", description="Constituency parse tree nodes for the sentences in this document."
        ),
    ] = None
    """
    Constituency parse tree nodes for the sentences in this document.
    """

    constituency_root: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="constituencyRoot"),
        pydantic.Field(
            alias="constituencyRoot",
            description='The root node of the constituency tree for each sentence. If non-empty, the list of roots will be aligned with the sentences in the document. Note that some sentences may not have been parsed for various reasons; these sentences will be annotated with placeholder "stub parses". For details, see //nlp/saft/components/constituents/util/stub-parse.h.',
        ),
    ] = None
    """
    The root node of the constituency tree for each sentence. If non-empty, the list of roots will be aligned with the sentences in the document. Note that some sentences may not have been parsed for various reasons; these sentences will be annotated with placeholder "stub parses". For details, see //nlp/saft/components/constituents/util/stub-parse.h.
    """

    content_firstseen: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentFirstseen"),
        pydantic.Field(
            alias="contentFirstseen",
            description="Stores minimum of first time google successfully crawled a document, or indexed the document with contents (i.e, not roboted). It is stored as the number of seconds since epoch. See quality/historical/signals/firstseen/firstseen.proto",
        ),
    ] = None
    """
    Stores minimum of first time google successfully crawled a document, or indexed the document with contents (i.e, not roboted). It is stored as the number of seconds since epoch. See quality/historical/signals/firstseen/firstseen.proto
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentType"),
        pydantic.Field(
            alias="contentType",
            description="Optional document content_type (from webutil/http/content-type.proto). Used for setting the content_type when converting the SAFT Document to a CompositeDoc. Will be inferred if not given here.",
        ),
    ] = None
    """
    Optional document content_type (from webutil/http/content-type.proto). Used for setting the content_type when converting the SAFT Document to a CompositeDoc. Will be inferred if not given here.
    """

    contentage: typing.Optional[str] = pydantic.Field(default=None)
    """
    Age of the content of the document. For details, see: quality/historical/shingle/signals/contentage.proto The format has been translated to a canonical timestamp (seconds since epoch).
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    Document anchor date in YYYYMMDDhhmmss format.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifier for document.
    """

    entity: typing.Optional[typing.List[NlpSaftEntity]] = pydantic.Field(default=None)
    """
    Entities in the document.
    """

    entity_label: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="entityLabel"),
        pydantic.Field(
            alias="entityLabel",
            description="Entity labels used in this document. This field is used to define labels for the Entity::entity_type_probability field, which contains corresponding probabilities. WARNING: This field is deprecated. go/saft-replace-deprecated-entity-type",
        ),
    ] = None
    """
    Entity labels used in this document. This field is used to define labels for the Entity::entity_type_probability field, which contains corresponding probabilities. WARNING: This field is deprecated. go/saft-replace-deprecated-entity-type
    """

    focus_entity: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="focusEntity"),
        pydantic.Field(
            alias="focusEntity",
            description="Focus entity. For lexicon articles, like Wikipedia pages, a document is often about a certain entity. This is the local entity id of the focus entity for the document.",
        ),
    ] = None
    """
    Focus entity. For lexicon articles, like Wikipedia pages, a document is often about a certain entity. This is the local entity id of the focus entity for the document.
    """

    golden: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Flag for indicating that the document is a gold-standard document. This can be used for putting additional weight on human-labeled documents in contrast to automatically labeled annotations.
    """

    http_headers: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="httpHeaders"),
        pydantic.Field(
            alias="httpHeaders",
            description="HTTP header for document. If the HTTP headers field is set it should be the complete header including the HTTP status line and the trailing cr/nl. HTTP headers are not required to be valid UTF-8. Per the HTTP/1.1 Syntax (RFC7230) standard, non-ASCII octets should be treated as opaque data.",
        ),
    ] = None
    """
    HTTP header for document. If the HTTP headers field is set it should be the complete header including the HTTP status line and the trailing cr/nl. HTTP headers are not required to be valid UTF-8. Per the HTTP/1.1 Syntax (RFC7230) standard, non-ASCII octets should be treated as opaque data.
    """

    hyperlink: typing.Optional[typing.List[NlpSaftHyperlink]] = pydantic.Field(default=None)
    """
    The hyperlinks in the document. Multiple hyperlinks are sorted in left-to-right order.
    """

    labeled_spans: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, NlpSaftLabeledSpans]],
        FieldMetadata(alias="labeledSpans"),
        pydantic.Field(
            alias="labeledSpans",
            description='Generic labeled spans (produced by the span labeling framework, go/saft-span-labeling). The map key identifies spans of the same type. By convention, it should be of the form "team_name/span_type_name".',
        ),
    ] = None
    """
    Generic labeled spans (produced by the span labeling framework, go/saft-span-labeling). The map key identifies spans of the same type. By convention, it should be of the form "team_name/span_type_name".
    """

    language: typing.Optional[int] = pydantic.Field(default=None)
    """
    Document language (default is English). This field's value maps cleanly to the i18n.languages.Language proto enum (i18n::languages::Language in C++).
    """

    last_significant_update: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastSignificantUpdate"),
        pydantic.Field(
            alias="lastSignificantUpdate",
            description="Last significant update of the page content, in the same format as the contentage field, and also derived from ContentAge.last_significant_update in quality/historical/shingle/signals/contentage.proto.",
        ),
    ] = None
    """
    Last significant update of the page content, in the same format as the contentage field, and also derived from ContentAge.last_significant_update in quality/historical/shingle/signals/contentage.proto.
    """

    measure: typing.Optional[typing.List[NlpSaftMeasure]] = pydantic.Field(default=None)
    """
    Measures in the documents. This covers both time expressions as well as physical quantities.
    """

    privacy_sensitive: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="privacySensitive"),
        pydantic.Field(
            alias="privacySensitive",
            description="True if this document contains privacy sensitive data. When the document is transferred in RPC calls the RPC should use SSL_PRIVACY_AND_INTEGRITY security level.",
        ),
    ] = None
    """
    True if this document contains privacy sensitive data. When the document is transferred in RPC calls the RPC should use SSL_PRIVACY_AND_INTEGRITY security level.
    """

    relation: typing.Optional[typing.List[NlpSaftRelation]] = pydantic.Field(default=None)
    """
    Relations between entities in the document.
    """

    rpc_error: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="rpcError"),
        pydantic.Field(alias="rpcError", description="True if some RPC which touched this document had an error."),
    ] = None
    """
    True if some RPC which touched this document had an error.
    """

    semantic_node: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSaftSemanticNode]],
        FieldMetadata(alias="semanticNode"),
        pydantic.Field(
            alias="semanticNode",
            description="The semantic nodes for the document represent arbitrary types of higher-level abstractions beyond entity mention coreference and binary relations between entities. These may include: n-ary relations, semantic frames or events. The semantic nodes for a document are the nodes in a directed acyclic graph, with an adjacency list representation.",
        ),
    ] = None
    """
    The semantic nodes for the document represent arbitrary types of higher-level abstractions beyond entity mention coreference and binary relations between entities. These may include: n-ary relations, semantic frames or events. The semantic nodes for a document are the nodes in a directed acyclic graph, with an adjacency list representation.
    """

    subsection: typing.Optional[typing.List["NlpSaftDocument"]] = pydantic.Field(default=None)
    """
    Sub-sections for document for dividing a document into volumes, parts, chapters, sections, etc.
    """

    syntactic_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="syntacticDate"),
        pydantic.Field(
            alias="syntacticDate",
            description="Document's syntactic date (e.g. date explicitly mentioned in the URL of the document or in the document title). It is stored as the number of seconds since epoch. See quality/timebased/syntacticdate/proto/syntactic-date.proto",
        ),
    ] = None
    """
    Document's syntactic date (e.g. date explicitly mentioned in the URL of the document or in the document title). It is stored as the number of seconds since epoch. See quality/timebased/syntacticdate/proto/syntactic-date.proto
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Raw text contents of document. (In docjoin attachments from the SAFT goldmine annotator this field will be empty.)
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional document title.
    """

    token: typing.Optional[typing.List[NlpSaftToken]] = pydantic.Field(default=None)
    """
    Tokenization of the document.
    """

    topic: typing.Optional[typing.List[NlpSaftDocumentTopic]] = None
    trace: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to enable component tracing during analysis of this document. See http://go/saft-tracing for details.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source document URL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSaftDocument)
