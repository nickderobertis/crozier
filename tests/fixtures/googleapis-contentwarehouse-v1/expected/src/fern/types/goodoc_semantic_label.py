

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_logical_entity import GoodocLogicalEntity
from .goodoc_ordinal import GoodocOrdinal
from .goodoc_overrides import GoodocOverrides
from .goodoc_semantic_label_column_details import GoodocSemanticLabelColumnDetails
from .goodoc_semantic_label_content_link import GoodocSemanticLabelContentLink
from .goodoc_semantic_label_edit_correction_candidate import GoodocSemanticLabelEditCorrectionCandidate
from .goodoc_semantic_label_snippet_filter import GoodocSemanticLabelSnippetFilter
from .goodoc_semantic_label_table_cell_details import GoodocSemanticLabelTableCellDetails
from .goodoc_semantic_label_table_details import GoodocSemanticLabelTableDetails
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GoodocSemanticLabel(UniversalBaseModel):
    """
    Label identifying a logical part of the page content. This applies mostly at Block level or Paragraph level (but can apply to Words or to arbitrary spans if needed).
    """

    alternate_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AlternateText"),
        pydantic.Field(
            alias="AlternateText",
            description="Alternate text for a sequence of the Goodoc, just for the element containing this label, or for a sequence starting from this element to the EndOfSpanningLabel. Typically this is inserted by automatic or manual OCR correction. We use text instead of editing the Goodoc directly since we dont usually have accurate symbol level bboxes for the alternate text. Also the original values from OCR are preserved. It is upto the application to do anything more intelligent like mapping words and finding potential symbol/word bboxes.",
        ),
    ] = None
    """
    Alternate text for a sequence of the Goodoc, just for the element containing this label, or for a sequence starting from this element to the EndOfSpanningLabel. Typically this is inserted by automatic or manual OCR correction. We use text instead of editing the Goodoc directly since we dont usually have accurate symbol level bboxes for the alternate text. Also the original values from OCR are preserved. It is upto the application to do anything more intelligent like mapping words and finding potential symbol/word bboxes.
    """

    attribute: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="Attribute"),
        pydantic.Field(
            alias="Attribute",
            description="Page elements can be given Attributes refining meaning/role. We keep this flexible by using strings instead of pre-determined enum values. But it is useful to list all such Attributes in use in ocr/goodoc/goodoc-semantics-attributes.h",
        ),
    ] = None
    """
    Page elements can be given Attributes refining meaning/role. We keep this flexible by using strings instead of pre-determined enum values. But it is useful to list all such Attributes in use in ocr/goodoc/goodoc-semantics-attributes.h
    """

    chapter_start: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ChapterStart"),
        pydantic.Field(alias="ChapterStart", description="Blocks that are at the beginning of chapters have this set:"),
    ] = None
    """
    Blocks that are at the beginning of chapters have this set:
    """

    cleanup_annotation: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="CleanupAnnotation"),
        pydantic.Field(alias="CleanupAnnotation"),
    ] = None
    continues_from_previous_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ContinuesFromPreviousPage"),
        pydantic.Field(alias="ContinuesFromPreviousPage"),
    ] = None
    continues_from_previous_page_hyphenated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ContinuesFromPreviousPageHyphenated"),
        pydantic.Field(
            alias="ContinuesFromPreviousPageHyphenated",
            description="When ContinuesFromPreviousPage=true, this bit can be set to note that the word fragment on the previous page ends in a hyphen.",
        ),
    ] = None
    """
    When ContinuesFromPreviousPage=true, this bit can be set to note that the word fragment on the previous page ends in a hyphen.
    """

    continues_on_next_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ContinuesOnNextPage"),
        pydantic.Field(
            alias="ContinuesOnNextPage",
            description="Paragraphs that span across pages can be identified with the following flags. Note that flows just connect Blocks across pages. These continuation flags imply something more specific -- the case of a single logical paragraph split over pages. Only the last Paragraph in the last Block within a given FlowThread() on a page can have ContinuesOnNextPage set. Similarly, only the first Paragraph in the first Block with a given FlowThread() on a page may have ContinuesFromPreviousPage set.",
        ),
    ] = None
    """
    Paragraphs that span across pages can be identified with the following flags. Note that flows just connect Blocks across pages. These continuation flags imply something more specific -- the case of a single logical paragraph split over pages. Only the last Paragraph in the last Block within a given FlowThread() on a page can have ContinuesOnNextPage set. Similarly, only the first Paragraph in the first Block with a given FlowThread() on a page may have ContinuesFromPreviousPage set.
    """

    end_of_spanning_label: typing_extensions.Annotated[
        typing.Optional[GoodocLogicalEntity],
        FieldMetadata(alias="EndOfSpanningLabel"),
        pydantic.Field(
            alias="EndOfSpanningLabel",
            description="Normally, a SemanticLabel applies exactly to the goodoc element that it is contained in (usually Block or Paragraph, sometimes Word). Occasionally, we need a SemanticLabel to span across the boundary or end before the boundary. For example, a URL may just be a few words within a Paragraph. In such cases, the SemanticLabel is added to the first element of the span and contains this LogicalEntity pointing to the last element of the span:",
        ),
    ] = None
    """
    Normally, a SemanticLabel applies exactly to the goodoc element that it is contained in (usually Block or Paragraph, sometimes Word). Occasionally, we need a SemanticLabel to span across the boundary or end before the boundary. For example, a URL may just be a few words within a Paragraph. In such cases, the SemanticLabel is added to the first element of the span and contains this LogicalEntity pointing to the last element of the span:
    """

    experimental_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="ExperimentalData"),
        pydantic.Field(
            alias="ExperimentalData",
            description="Message set for experimental algorithm data. Use case: We keep a set of features that was computed for the unsupervised caption extraction and store it here. Agora question producer will consume this message set to be embedded in a question. The experimental feature set can then be used later to pair up with ground truth labels for designing a supervised algorithm. Currently holding: o ocean/analysis/content/caption_data.proto's TextualElement",
        ),
    ] = None
    """
    Message set for experimental algorithm data. Use case: We keep a set of features that was computed for the unsupervised caption extraction and store it here. Agora question producer will consume this message set to be embedded in a question. The experimental feature set can then be used later to pair up with ground truth labels for designing a supervised algorithm. Currently holding: o ocean/analysis/content/caption_data.proto's TextualElement
    """

    flow: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Flow"),
        pydantic.Field(
            alias="Flow",
            description='Flow identifies a single sequential unit of text (or other content). It is only set on Blocks -- a flow identifies a sequence of Blocks. The default, main flow is just the empty string. The "FlowThread" of a block is the flow (if non-empty), suffixed with the block appearance. This is computed by GoodocUtils::FlowThread(). Paragraphs may be split over blocks in the same FlowThread, across pages. The following table shows how FlowThread gets computed: ## Flow Appearance FlowThread (empty) UNSPECIFIED "UNSPECIFIED" foo BODY "foo:BODY" Please use lower-case strings for flows (such as article-33-box). One useful way to think of flows is this: A logical unit of interest in a a Document (for example, an article) would be identified by a starting block, an ending block, and a list of flows of interest within the [start, end) span. message Article { (page#, block#): article_start; (page#, block#): article_end; repeated string flows; } The reading order of blocks, paragraphs/etc within this article would be the same order as present in the goodoc itself. Some applications (such as rendering) may want to process the article by running over all the flows together, others (such as indexing) may want to deal with the FlowThreads one after the other.',
        ),
    ] = None
    """
    Flow identifies a single sequential unit of text (or other content). It is only set on Blocks -- a flow identifies a sequence of Blocks. The default, main flow is just the empty string. The "FlowThread" of a block is the flow (if non-empty), suffixed with the block appearance. This is computed by GoodocUtils::FlowThread(). Paragraphs may be split over blocks in the same FlowThread, across pages. The following table shows how FlowThread gets computed: ## Flow Appearance FlowThread (empty) UNSPECIFIED "UNSPECIFIED" foo BODY "foo:BODY" Please use lower-case strings for flows (such as article-33-box). One useful way to think of flows is this: A logical unit of interest in a a Document (for example, an article) would be identified by a starting block, an ending block, and a list of flows of interest within the [start, end) span. message Article { (page#, block#): article_start; (page#, block#): article_end; repeated string flows; } The reading order of blocks, paragraphs/etc within this article would be the same order as present in the goodoc itself. Some applications (such as rendering) may want to process the article by running over all the flows together, others (such as indexing) may want to deal with the FlowThreads one after the other.
    """

    modification_record: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ModificationRecord"),
        pydantic.Field(
            alias="ModificationRecord",
            description="This field can be used to record the steps by which AlternateText for a sequence of the Goodoc is generated.",
        ),
    ] = None
    """
    This field can be used to record the steps by which AlternateText for a sequence of the Goodoc is generated.
    """

    page_number_ordinal: typing_extensions.Annotated[
        typing.Optional[GoodocOrdinal],
        FieldMetadata(alias="PageNumberOrdinal"),
        pydantic.Field(alias="PageNumberOrdinal", description="If Appearence is PAGE_NUMBER:"),
    ] = None
    """
    If Appearence is PAGE_NUMBER:
    """

    appearance: typing.Optional[int] = None
    columndetails: typing.Optional[GoodocSemanticLabelColumnDetails] = None
    contentlink: typing.Optional[GoodocSemanticLabelContentLink] = None
    editcorrectioncandidate: typing.Optional[typing.List[GoodocSemanticLabelEditCorrectionCandidate]] = None
    overrides: typing.Optional[GoodocOverrides] = pydantic.Field(default=None)
    """
    Structure overrides: typically manual corrections to goodoc renderings.
    """

    snippetfilter: typing.Optional[typing.List[GoodocSemanticLabelSnippetFilter]] = None
    tablecelldetails: typing.Optional[GoodocSemanticLabelTableCellDetails] = None
    tabledetails: typing.Optional[GoodocSemanticLabelTableDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
