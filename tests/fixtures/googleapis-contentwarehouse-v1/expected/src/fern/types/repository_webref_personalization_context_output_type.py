

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefPersonalizationContextOutputType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    USER_CORRECTIONS = "USER_CORRECTIONS"
    MEDIA_HISTORY = "MEDIA_HISTORY"
    ANIMA_ENTITY_INTERESTS = "ANIMA_ENTITY_INTERESTS"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        user_corrections: typing.Callable[[], T_Result],
        media_history: typing.Callable[[], T_Result],
        anima_entity_interests: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefPersonalizationContextOutputType.UNKNOWN:
            return unknown()
        if self is RepositoryWebrefPersonalizationContextOutputType.USER_CORRECTIONS:
            return user_corrections()
        if self is RepositoryWebrefPersonalizationContextOutputType.MEDIA_HISTORY:
            return media_history()
        if self is RepositoryWebrefPersonalizationContextOutputType.ANIMA_ENTITY_INTERESTS:
            return anima_entity_interests()
