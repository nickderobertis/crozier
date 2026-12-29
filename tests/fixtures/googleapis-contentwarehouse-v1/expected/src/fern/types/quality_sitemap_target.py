

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .generic_snippet_response import GenericSnippetResponse
from .quality_sitemap_scoring_signals import QualitySitemapScoringSignals
from .www_result_info_sub_image_doc_info import WwwResultInfoSubImageDocInfo


class QualitySitemapTarget(UniversalBaseModel):
    """
    Represents a single sitelink target, contains basic information used to display the target (such as url and title) and to, maybe, dynamically change the way targets are selected and/or ranked (such as score and is_mobile). Please update the TargetInternal message if you make a change to this proto. See "Note on adding new fields".
    """

    deprecated_snippet: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="DEPRECATEDSnippet"),
        pydantic.Field(alias="DEPRECATEDSnippet"),
    ] = None
    is_good_for_mobile: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isGoodForMobile"), pydantic.Field(alias="isGoodForMobile")
    ] = None
    is_mobile_n1dup: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isMobileN1dup"), pydantic.Field(alias="isMobileN1dup")
    ] = None
    languages: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The languages of the document, taken from its cdoc.properties().languages()
    """

    salient_image: typing_extensions.Annotated[
        typing.Optional[WwwResultInfoSubImageDocInfo],
        FieldMetadata(alias="salientImage"),
        pydantic.Field(
            alias="salientImage",
            description="The image data will be copied from the DocInfo response, and will be retrieved online, so this field should not be populated during indexing. This is a temporary field for experimentation.",
        ),
    ] = None
    """
    The image data will be copied from the DocInfo response, and will be retrieved online, so this field should not be populated during indexing. This is a temporary field for experimentation.
    """

    score: typing.Optional[float] = None
    scoring_signals: typing_extensions.Annotated[
        typing.Optional[QualitySitemapScoringSignals],
        FieldMetadata(alias="scoringSignals"),
        pydantic.Field(alias="scoringSignals"),
    ] = None
    section_texts: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="sectionTexts"),
        pydantic.Field(
            alias="sectionTexts", description="Section texts used for Page Anchors Preview (go/page-anchor-preview-dd)."
        ),
    ] = None
    """
    Section texts used for Page Anchors Preview (go/page-anchor-preview-dd).
    """

    snippet_response: typing_extensions.Annotated[
        typing.Optional[GenericSnippetResponse],
        FieldMetadata(alias="snippetResponse"),
        pydantic.Field(
            alias="snippetResponse", description="The snippet response for the target document for an empty query."
        ),
    ] = None
    """
    The snippet response for the target document for an empty query.
    """

    source_anchor: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sourceAnchor"), pydantic.Field(alias="sourceAnchor")
    ] = None
    title: typing.Optional[str] = None
    two_level_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="twoLevelScore"), pydantic.Field(alias="twoLevelScore")
    ] = None
    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
