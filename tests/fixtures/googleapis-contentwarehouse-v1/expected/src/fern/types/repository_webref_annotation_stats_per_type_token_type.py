

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefAnnotationStatsPerTypeTokenType(enum.StrEnum):
    """
    The segment type.
    """

    INVALID = "INVALID"
    CONTENT = "CONTENT"
    URL = "URL"
    ANCHOR = "ANCHOR"
    QUERY = "QUERY"
    INSTANT_QUERY = "INSTANT_QUERY"
    A_HREF_TAG = "A_HREF_TAG"
    LINK_HREF_TAG = "LINK_HREF_TAG"
    IMG_ALT_TAG = "IMG_ALT_TAG"
    IMG_SRC_TAG = "IMG_SRC_TAG"
    META_CONTENT_TAG = "META_CONTENT_TAG"
    TITLE = "TITLE"
    ANY = "ANY"
    IMAGE_QUERY = "IMAGE_QUERY"
    PASSAGE_QUERY = "PASSAGE_QUERY"
    CONTEXT_ENTITY = "CONTEXT_ENTITY"
    RESULT_ENTITY = "RESULT_ENTITY"
    CONTEXT_QUERY = "CONTEXT_QUERY"
    SIMILAR_QUERIES = "SIMILAR_QUERIES"
    SPORE_GRAPH = "SPORE_GRAPH"
    OFFDOMAIN_ANCHOR = "OFFDOMAIN_ANCHOR"
    ONSITE_ANCHOR = "ONSITE_ANCHOR"
    NAME_CANDIDATE = "NAME_CANDIDATE"
    TOPIC_LINK = "TOPIC_LINK"
    QUERY_NAME_CANDIDATE = "QUERY_NAME_CANDIDATE"
    ANCHOR_NAME_CANDIDATE = "ANCHOR_NAME_CANDIDATE"
    REFERENCE_PAGE_URL = "REFERENCE_PAGE_URL"
    REFERENCE_PAGE_LINK = "REFERENCE_PAGE_LINK"
    STRONG_IDENTIFIER = "STRONG_IDENTIFIER"
    REFERENCE_PAGE_URL_INLINK = "REFERENCE_PAGE_URL_INLINK"
    REFERENCE_PAGE_LINK_INLINK = "REFERENCE_PAGE_LINK_INLINK"
    GEO_LINK = "GEO_LINK"
    VIDEO_TRANSCRIPT = "VIDEO_TRANSCRIPT"
    VIDEO_OCR = "VIDEO_OCR"
    IMAGE_OCR = "IMAGE_OCR"
    LENS = "LENS"
    VIDEO_DESCRIPTION = "VIDEO_DESCRIPTION"
    ONLY_LOOKUP_METADATA = "ONLY_LOOKUP_METADATA"
    DEPRECATED_ENTITY_METADATA = "DEPRECATED_ENTITY_METADATA"
    DEPRECATED_PRINCIPAL_NAME = "DEPRECATED_PRINCIPAL_NAME"
    DEPRECATED_NAME_BLACKLIST = "DEPRECATED_NAME_BLACKLIST"
    DEPRECATED_ENTITY_CONTEXT_TOKENS = "DEPRECATED_ENTITY_CONTEXT_TOKENS"
    DEPRECATED_INJECTED_NAME_CANDIDATE = "DEPRECATED_INJECTED_NAME_CANDIDATE"
    DEPRECATED_EMBEDDED_CONTENT = "DEPRECATED_EMBEDDED_CONTENT"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        content: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        anchor: typing.Callable[[], T_Result],
        query: typing.Callable[[], T_Result],
        instant_query: typing.Callable[[], T_Result],
        a_href_tag: typing.Callable[[], T_Result],
        link_href_tag: typing.Callable[[], T_Result],
        img_alt_tag: typing.Callable[[], T_Result],
        img_src_tag: typing.Callable[[], T_Result],
        meta_content_tag: typing.Callable[[], T_Result],
        title: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
        image_query: typing.Callable[[], T_Result],
        passage_query: typing.Callable[[], T_Result],
        context_entity: typing.Callable[[], T_Result],
        result_entity: typing.Callable[[], T_Result],
        context_query: typing.Callable[[], T_Result],
        similar_queries: typing.Callable[[], T_Result],
        spore_graph: typing.Callable[[], T_Result],
        offdomain_anchor: typing.Callable[[], T_Result],
        onsite_anchor: typing.Callable[[], T_Result],
        name_candidate: typing.Callable[[], T_Result],
        topic_link: typing.Callable[[], T_Result],
        query_name_candidate: typing.Callable[[], T_Result],
        anchor_name_candidate: typing.Callable[[], T_Result],
        reference_page_url: typing.Callable[[], T_Result],
        reference_page_link: typing.Callable[[], T_Result],
        strong_identifier: typing.Callable[[], T_Result],
        reference_page_url_inlink: typing.Callable[[], T_Result],
        reference_page_link_inlink: typing.Callable[[], T_Result],
        geo_link: typing.Callable[[], T_Result],
        video_transcript: typing.Callable[[], T_Result],
        video_ocr: typing.Callable[[], T_Result],
        image_ocr: typing.Callable[[], T_Result],
        lens: typing.Callable[[], T_Result],
        video_description: typing.Callable[[], T_Result],
        only_lookup_metadata: typing.Callable[[], T_Result],
        deprecated_entity_metadata: typing.Callable[[], T_Result],
        deprecated_principal_name: typing.Callable[[], T_Result],
        deprecated_name_blacklist: typing.Callable[[], T_Result],
        deprecated_entity_context_tokens: typing.Callable[[], T_Result],
        deprecated_injected_name_candidate: typing.Callable[[], T_Result],
        deprecated_embedded_content: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.INVALID:
            return invalid()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.CONTENT:
            return content()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.URL:
            return url()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.ANCHOR:
            return anchor()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.QUERY:
            return query()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.INSTANT_QUERY:
            return instant_query()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.A_HREF_TAG:
            return a_href_tag()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.LINK_HREF_TAG:
            return link_href_tag()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.IMG_ALT_TAG:
            return img_alt_tag()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.IMG_SRC_TAG:
            return img_src_tag()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.META_CONTENT_TAG:
            return meta_content_tag()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.TITLE:
            return title()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.ANY:
            return any()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.IMAGE_QUERY:
            return image_query()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.PASSAGE_QUERY:
            return passage_query()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.CONTEXT_ENTITY:
            return context_entity()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.RESULT_ENTITY:
            return result_entity()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.CONTEXT_QUERY:
            return context_query()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.SIMILAR_QUERIES:
            return similar_queries()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.SPORE_GRAPH:
            return spore_graph()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.OFFDOMAIN_ANCHOR:
            return offdomain_anchor()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.ONSITE_ANCHOR:
            return onsite_anchor()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.NAME_CANDIDATE:
            return name_candidate()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.TOPIC_LINK:
            return topic_link()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.QUERY_NAME_CANDIDATE:
            return query_name_candidate()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.ANCHOR_NAME_CANDIDATE:
            return anchor_name_candidate()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.REFERENCE_PAGE_URL:
            return reference_page_url()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.REFERENCE_PAGE_LINK:
            return reference_page_link()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.STRONG_IDENTIFIER:
            return strong_identifier()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.REFERENCE_PAGE_URL_INLINK:
            return reference_page_url_inlink()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.REFERENCE_PAGE_LINK_INLINK:
            return reference_page_link_inlink()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.GEO_LINK:
            return geo_link()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.VIDEO_TRANSCRIPT:
            return video_transcript()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.VIDEO_OCR:
            return video_ocr()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.IMAGE_OCR:
            return image_ocr()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.LENS:
            return lens()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.VIDEO_DESCRIPTION:
            return video_description()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.ONLY_LOOKUP_METADATA:
            return only_lookup_metadata()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.DEPRECATED_ENTITY_METADATA:
            return deprecated_entity_metadata()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.DEPRECATED_PRINCIPAL_NAME:
            return deprecated_principal_name()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.DEPRECATED_NAME_BLACKLIST:
            return deprecated_name_blacklist()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.DEPRECATED_ENTITY_CONTEXT_TOKENS:
            return deprecated_entity_context_tokens()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.DEPRECATED_INJECTED_NAME_CANDIDATE:
            return deprecated_injected_name_candidate()
        if self is RepositoryWebrefAnnotationStatsPerTypeTokenType.DEPRECATED_EMBEDDED_CONTENT:
            return deprecated_embedded_content()
