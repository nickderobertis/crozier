

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SnippetExtraInfoSnippetCandidateInfoSnippetType(enum.StrEnum):
    SNIPPET_TYPE_UNSPECIFIED = "SNIPPET_TYPE_UNSPECIFIED"
    SEQUENCE = "SEQUENCE"
    SEQUENCE_V2 = "SEQUENCE_V2"
    FULL = "FULL"
    META = "META"
    LEADING_TEXT = "LEADING_TEXT"
    FULL_V2 = "FULL_V2"
    SAFT_SENTENCE = "SAFT_SENTENCE"
    RADISH_SENTENCE = "RADISH_SENTENCE"
    RADISH_LIST = "RADISH_LIST"
    RADISH_TABLE = "RADISH_TABLE"
    ANNOTATED_FULL = "ANNOTATED_FULL"
    OFFLINE_RADISH_SENTENCE = "OFFLINE_RADISH_SENTENCE"
    OFFLINE_RADISH_LIST = "OFFLINE_RADISH_LIST"
    OFFLINE_RADISH_TABLE = "OFFLINE_RADISH_TABLE"
    OFFLINE_LEADING_TEXT = "OFFLINE_LEADING_TEXT"
    PEREGRINE = "PEREGRINE"
    LLM_EXTRACTIVE = "LLM_EXTRACTIVE"

    def visit(
        self,
        snippet_type_unspecified: typing.Callable[[], T_Result],
        sequence: typing.Callable[[], T_Result],
        sequence_v2: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
        meta: typing.Callable[[], T_Result],
        leading_text: typing.Callable[[], T_Result],
        full_v2: typing.Callable[[], T_Result],
        saft_sentence: typing.Callable[[], T_Result],
        radish_sentence: typing.Callable[[], T_Result],
        radish_list: typing.Callable[[], T_Result],
        radish_table: typing.Callable[[], T_Result],
        annotated_full: typing.Callable[[], T_Result],
        offline_radish_sentence: typing.Callable[[], T_Result],
        offline_radish_list: typing.Callable[[], T_Result],
        offline_radish_table: typing.Callable[[], T_Result],
        offline_leading_text: typing.Callable[[], T_Result],
        peregrine: typing.Callable[[], T_Result],
        llm_extractive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.SNIPPET_TYPE_UNSPECIFIED:
            return snippet_type_unspecified()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.SEQUENCE:
            return sequence()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.SEQUENCE_V2:
            return sequence_v2()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.FULL:
            return full()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.META:
            return meta()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.LEADING_TEXT:
            return leading_text()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.FULL_V2:
            return full_v2()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.SAFT_SENTENCE:
            return saft_sentence()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.RADISH_SENTENCE:
            return radish_sentence()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.RADISH_LIST:
            return radish_list()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.RADISH_TABLE:
            return radish_table()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.ANNOTATED_FULL:
            return annotated_full()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.OFFLINE_RADISH_SENTENCE:
            return offline_radish_sentence()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.OFFLINE_RADISH_LIST:
            return offline_radish_list()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.OFFLINE_RADISH_TABLE:
            return offline_radish_table()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.OFFLINE_LEADING_TEXT:
            return offline_leading_text()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.PEREGRINE:
            return peregrine()
        if self is SnippetExtraInfoSnippetCandidateInfoSnippetType.LLM_EXTRACTIVE:
            return llm_extractive()
