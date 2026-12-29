

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaMediaAnnotationSource(enum.StrEnum):
    UNKNOWN_SOURCE = "UNKNOWN_SOURCE"
    USER_CREATED = "USER_CREATED"
    FAVORITES = "FAVORITES"
    RECENT = "RECENT"
    PUBLIC = "PUBLIC"
    USER_OWNED = "USER_OWNED"
    PROVIDER_CURATED = "PROVIDER_CURATED"
    CLIENT_REPORTED = "CLIENT_REPORTED"

    def visit(
        self,
        unknown_source: typing.Callable[[], T_Result],
        user_created: typing.Callable[[], T_Result],
        favorites: typing.Callable[[], T_Result],
        recent: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
        user_owned: typing.Callable[[], T_Result],
        provider_curated: typing.Callable[[], T_Result],
        client_reported: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaMediaAnnotationSource.UNKNOWN_SOURCE:
            return unknown_source()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationSource.USER_CREATED:
            return user_created()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationSource.FAVORITES:
            return favorites()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationSource.RECENT:
            return recent()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationSource.PUBLIC:
            return public()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationSource.USER_OWNED:
            return user_owned()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationSource.PROVIDER_CURATED:
            return provider_curated()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationSource.CLIENT_REPORTED:
            return client_reported()
