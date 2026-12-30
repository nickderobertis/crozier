

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchVideoAnchorAnchorType(enum.StrEnum):
    """
    Specifies the type of the anchor.
    """

    UNKNOWN = "UNKNOWN"
    DESCRIPTION_ANCHOR = "DESCRIPTION_ANCHOR"
    LIST = "LIST"
    OCR = "OCR"
    LIST_ENTITY = "LIST_ENTITY"
    CAPTION_ENTITY = "CAPTION_ENTITY"
    KEY_MOMENT = "KEY_MOMENT"
    QUESTION_AND_ANSWER = "QUESTION_AND_ANSWER"
    MARKUP = "MARKUP"
    OCR_ASR = "OCR_ASR"
    ASR_SPAN = "ASR_SPAN"
    INSTRUCTION = "INSTRUCTION"
    DESCRIPTION_SPAN = "DESCRIPTION_SPAN"
    EXPERIMENTAL_MORE_VIDEO_ANSWERS = "EXPERIMENTAL_MORE_VIDEO_ANSWERS"
    SHOPPING_OPINIONS = "SHOPPING_OPINIONS"
    GENERATED_QUERY = "GENERATED_QUERY"
    HIGHLIGHTED_SNIPPET = "HIGHLIGHTED_SNIPPET"
    SHORT_TOPIC_HEADING_GROUP = "SHORT_TOPIC_HEADING_GROUP"
    SHOPPING_ASR_SPAN = "SHOPPING_ASR_SPAN"
    RADISH_QA = "RADISH_QA"
    GENERATIVE_ASR = "GENERATIVE_ASR"
    ASR_TRANSCRIPT = "ASR_TRANSCRIPT"
    COMMENT = "COMMENT"
    GENERATIVE_ASR_V2 = "GENERATIVE_ASR_V2"
    SUMMARY_SEGMENT = "SUMMARY_SEGMENT"
    OCR_EDU = "OCR_EDU"
    ASR_SPAN_EDU = "ASR_SPAN_EDU"
    GENERATIVE_ASR_I18N = "GENERATIVE_ASR_I18N"
    YT_AUTO_CHAPTERS = "YT_AUTO_CHAPTERS"
    OCR_I18N = "OCR_I18N"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        description_anchor: typing.Callable[[], T_Result],
        list_: typing.Callable[[], T_Result],
        ocr: typing.Callable[[], T_Result],
        list_entity: typing.Callable[[], T_Result],
        caption_entity: typing.Callable[[], T_Result],
        key_moment: typing.Callable[[], T_Result],
        question_and_answer: typing.Callable[[], T_Result],
        markup: typing.Callable[[], T_Result],
        ocr_asr: typing.Callable[[], T_Result],
        asr_span: typing.Callable[[], T_Result],
        instruction: typing.Callable[[], T_Result],
        description_span: typing.Callable[[], T_Result],
        experimental_more_video_answers: typing.Callable[[], T_Result],
        shopping_opinions: typing.Callable[[], T_Result],
        generated_query: typing.Callable[[], T_Result],
        highlighted_snippet: typing.Callable[[], T_Result],
        short_topic_heading_group: typing.Callable[[], T_Result],
        shopping_asr_span: typing.Callable[[], T_Result],
        radish_qa: typing.Callable[[], T_Result],
        generative_asr: typing.Callable[[], T_Result],
        asr_transcript: typing.Callable[[], T_Result],
        comment: typing.Callable[[], T_Result],
        generative_asr_v2: typing.Callable[[], T_Result],
        summary_segment: typing.Callable[[], T_Result],
        ocr_edu: typing.Callable[[], T_Result],
        asr_span_edu: typing.Callable[[], T_Result],
        generative_asr_i18n: typing.Callable[[], T_Result],
        yt_auto_chapters: typing.Callable[[], T_Result],
        ocr_i18n: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchVideoAnchorAnchorType.UNKNOWN:
            return unknown()
        if self is VideoContentSearchVideoAnchorAnchorType.DESCRIPTION_ANCHOR:
            return description_anchor()
        if self is VideoContentSearchVideoAnchorAnchorType.LIST:
            return list_()
        if self is VideoContentSearchVideoAnchorAnchorType.OCR:
            return ocr()
        if self is VideoContentSearchVideoAnchorAnchorType.LIST_ENTITY:
            return list_entity()
        if self is VideoContentSearchVideoAnchorAnchorType.CAPTION_ENTITY:
            return caption_entity()
        if self is VideoContentSearchVideoAnchorAnchorType.KEY_MOMENT:
            return key_moment()
        if self is VideoContentSearchVideoAnchorAnchorType.QUESTION_AND_ANSWER:
            return question_and_answer()
        if self is VideoContentSearchVideoAnchorAnchorType.MARKUP:
            return markup()
        if self is VideoContentSearchVideoAnchorAnchorType.OCR_ASR:
            return ocr_asr()
        if self is VideoContentSearchVideoAnchorAnchorType.ASR_SPAN:
            return asr_span()
        if self is VideoContentSearchVideoAnchorAnchorType.INSTRUCTION:
            return instruction()
        if self is VideoContentSearchVideoAnchorAnchorType.DESCRIPTION_SPAN:
            return description_span()
        if self is VideoContentSearchVideoAnchorAnchorType.EXPERIMENTAL_MORE_VIDEO_ANSWERS:
            return experimental_more_video_answers()
        if self is VideoContentSearchVideoAnchorAnchorType.SHOPPING_OPINIONS:
            return shopping_opinions()
        if self is VideoContentSearchVideoAnchorAnchorType.GENERATED_QUERY:
            return generated_query()
        if self is VideoContentSearchVideoAnchorAnchorType.HIGHLIGHTED_SNIPPET:
            return highlighted_snippet()
        if self is VideoContentSearchVideoAnchorAnchorType.SHORT_TOPIC_HEADING_GROUP:
            return short_topic_heading_group()
        if self is VideoContentSearchVideoAnchorAnchorType.SHOPPING_ASR_SPAN:
            return shopping_asr_span()
        if self is VideoContentSearchVideoAnchorAnchorType.RADISH_QA:
            return radish_qa()
        if self is VideoContentSearchVideoAnchorAnchorType.GENERATIVE_ASR:
            return generative_asr()
        if self is VideoContentSearchVideoAnchorAnchorType.ASR_TRANSCRIPT:
            return asr_transcript()
        if self is VideoContentSearchVideoAnchorAnchorType.COMMENT:
            return comment()
        if self is VideoContentSearchVideoAnchorAnchorType.GENERATIVE_ASR_V2:
            return generative_asr_v2()
        if self is VideoContentSearchVideoAnchorAnchorType.SUMMARY_SEGMENT:
            return summary_segment()
        if self is VideoContentSearchVideoAnchorAnchorType.OCR_EDU:
            return ocr_edu()
        if self is VideoContentSearchVideoAnchorAnchorType.ASR_SPAN_EDU:
            return asr_span_edu()
        if self is VideoContentSearchVideoAnchorAnchorType.GENERATIVE_ASR_I18N:
            return generative_asr_i18n()
        if self is VideoContentSearchVideoAnchorAnchorType.YT_AUTO_CHAPTERS:
            return yt_auto_chapters()
        if self is VideoContentSearchVideoAnchorAnchorType.OCR_I18N:
            return ocr_i18n()
