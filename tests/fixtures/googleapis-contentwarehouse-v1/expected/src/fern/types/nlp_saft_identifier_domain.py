

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftIdentifierDomain(enum.StrEnum):
    """
    Domain for the identifier.
    """

    WIKIPEDIA_ARTICLE_NAME = "WIKIPEDIA_ARTICLE_NAME"
    WEBREFERENCES_ID = "WEBREFERENCES_ID"
    FREEBASE_MID = "FREEBASE_MID"
    WIKIPEDIA_ARTICLE_ID = "WIKIPEDIA_ARTICLE_ID"
    CANONICAL_URL = "CANONICAL_URL"
    FREEBASE_TOPIC = "FREEBASE_TOPIC"
    FREEBASE_MID_CHAIN = "FREEBASE_MID_CHAIN"
    FREEBASE_ID = "FREEBASE_ID"
    OYSTER_FEATURE_ID = "OYSTER_FEATURE_ID"
    WORDNET_SENSE_KEY = "WORDNET_SENSE_KEY"
    EXACT_STRING_MATCH = "EXACT_STRING_MATCH"
    GOOGLE_PLAY_ID = "GOOGLE_PLAY_ID"
    GOOGLE_PLAY_DEVELOPER = "GOOGLE_PLAY_DEVELOPER"
    GOOGLE_PLAY_TITLE = "GOOGLE_PLAY_TITLE"
    OXFORD_ID = "OXFORD_ID"
    NOUN_COMPOUND = "NOUN_COMPOUND"

    def visit(
        self,
        wikipedia_article_name: typing.Callable[[], T_Result],
        webreferences_id: typing.Callable[[], T_Result],
        freebase_mid: typing.Callable[[], T_Result],
        wikipedia_article_id: typing.Callable[[], T_Result],
        canonical_url: typing.Callable[[], T_Result],
        freebase_topic: typing.Callable[[], T_Result],
        freebase_mid_chain: typing.Callable[[], T_Result],
        freebase_id: typing.Callable[[], T_Result],
        oyster_feature_id: typing.Callable[[], T_Result],
        wordnet_sense_key: typing.Callable[[], T_Result],
        exact_string_match: typing.Callable[[], T_Result],
        google_play_id: typing.Callable[[], T_Result],
        google_play_developer: typing.Callable[[], T_Result],
        google_play_title: typing.Callable[[], T_Result],
        oxford_id: typing.Callable[[], T_Result],
        noun_compound: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftIdentifierDomain.WIKIPEDIA_ARTICLE_NAME:
            return wikipedia_article_name()
        if self is NlpSaftIdentifierDomain.WEBREFERENCES_ID:
            return webreferences_id()
        if self is NlpSaftIdentifierDomain.FREEBASE_MID:
            return freebase_mid()
        if self is NlpSaftIdentifierDomain.WIKIPEDIA_ARTICLE_ID:
            return wikipedia_article_id()
        if self is NlpSaftIdentifierDomain.CANONICAL_URL:
            return canonical_url()
        if self is NlpSaftIdentifierDomain.FREEBASE_TOPIC:
            return freebase_topic()
        if self is NlpSaftIdentifierDomain.FREEBASE_MID_CHAIN:
            return freebase_mid_chain()
        if self is NlpSaftIdentifierDomain.FREEBASE_ID:
            return freebase_id()
        if self is NlpSaftIdentifierDomain.OYSTER_FEATURE_ID:
            return oyster_feature_id()
        if self is NlpSaftIdentifierDomain.WORDNET_SENSE_KEY:
            return wordnet_sense_key()
        if self is NlpSaftIdentifierDomain.EXACT_STRING_MATCH:
            return exact_string_match()
        if self is NlpSaftIdentifierDomain.GOOGLE_PLAY_ID:
            return google_play_id()
        if self is NlpSaftIdentifierDomain.GOOGLE_PLAY_DEVELOPER:
            return google_play_developer()
        if self is NlpSaftIdentifierDomain.GOOGLE_PLAY_TITLE:
            return google_play_title()
        if self is NlpSaftIdentifierDomain.OXFORD_ID:
            return oxford_id()
        if self is NlpSaftIdentifierDomain.NOUN_COMPOUND:
            return noun_compound()
