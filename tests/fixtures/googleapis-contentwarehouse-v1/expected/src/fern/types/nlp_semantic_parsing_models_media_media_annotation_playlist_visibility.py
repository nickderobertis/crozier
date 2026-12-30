

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaMediaAnnotationPlaylistVisibility(enum.StrEnum):
    """
    Visibility setting of the retrieved playlist.
    """

    UNSPECIFIED = "UNSPECIFIED"
    VISIBILITY_PUBLIC = "VISIBILITY_PUBLIC"
    VISIBILITY_PRIVATE = "VISIBILITY_PRIVATE"
    VISIBILITY_UNLISTED = "VISIBILITY_UNLISTED"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        visibility_public: typing.Callable[[], T_Result],
        visibility_private: typing.Callable[[], T_Result],
        visibility_unlisted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaMediaAnnotationPlaylistVisibility.UNSPECIFIED:
            return unspecified()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationPlaylistVisibility.VISIBILITY_PUBLIC:
            return visibility_public()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationPlaylistVisibility.VISIBILITY_PRIVATE:
            return visibility_private()
        if self is NlpSemanticParsingModelsMediaMediaAnnotationPlaylistVisibility.VISIBILITY_UNLISTED:
            return visibility_unlisted()
