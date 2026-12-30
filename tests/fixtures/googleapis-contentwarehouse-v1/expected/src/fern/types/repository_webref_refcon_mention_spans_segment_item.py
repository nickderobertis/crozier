

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefRefconMentionSpansSegmentItem(enum.StrEnum):
    CONTENT = "CONTENT"
    ANCHOR = "ANCHOR"
    QUERY = "QUERY"
    URL = "URL"
    TITLE = "TITLE"
    IMAGE_QUERY = "IMAGE_QUERY"
    PASSAGE_QUERY = "PASSAGE_QUERY"
    CONTEXT_ENTITY = "CONTEXT_ENTITY"
    CONTEXT_QUERY = "CONTEXT_QUERY"
    SPORE_GRAPH = "SPORE_GRAPH"
    META_CONTENT_TAG = "META_CONTENT_TAG"
    IMG_ALT_TAG = "IMG_ALT_TAG"
    INSTANT_QUERY = "INSTANT_QUERY"
    VIDEO_TRANSCRIPT = "VIDEO_TRANSCRIPT"
    VIDEO_OCR = "VIDEO_OCR"
    IMAGE_OCR = "IMAGE_OCR"
    LENS = "LENS"
    VIDEO_DESCRIPTION = "VIDEO_DESCRIPTION"

    def visit(
        self,
        content: typing.Callable[[], T_Result],
        anchor: typing.Callable[[], T_Result],
        query: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        title: typing.Callable[[], T_Result],
        image_query: typing.Callable[[], T_Result],
        passage_query: typing.Callable[[], T_Result],
        context_entity: typing.Callable[[], T_Result],
        context_query: typing.Callable[[], T_Result],
        spore_graph: typing.Callable[[], T_Result],
        meta_content_tag: typing.Callable[[], T_Result],
        img_alt_tag: typing.Callable[[], T_Result],
        instant_query: typing.Callable[[], T_Result],
        video_transcript: typing.Callable[[], T_Result],
        video_ocr: typing.Callable[[], T_Result],
        image_ocr: typing.Callable[[], T_Result],
        lens: typing.Callable[[], T_Result],
        video_description: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.CONTENT:
            return content()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.ANCHOR:
            return anchor()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.QUERY:
            return query()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.URL:
            return url()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.TITLE:
            return title()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.IMAGE_QUERY:
            return image_query()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.PASSAGE_QUERY:
            return passage_query()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.CONTEXT_ENTITY:
            return context_entity()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.CONTEXT_QUERY:
            return context_query()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.SPORE_GRAPH:
            return spore_graph()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.META_CONTENT_TAG:
            return meta_content_tag()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.IMG_ALT_TAG:
            return img_alt_tag()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.INSTANT_QUERY:
            return instant_query()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.VIDEO_TRANSCRIPT:
            return video_transcript()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.VIDEO_OCR:
            return video_ocr()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.IMAGE_OCR:
            return image_ocr()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.LENS:
            return lens()
        if self is RepositoryWebrefRefconMentionSpansSegmentItem.VIDEO_DESCRIPTION:
            return video_description()
