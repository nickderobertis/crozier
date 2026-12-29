

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryApiItagSpecificMetadataState(enum.StrEnum):
    """
    Indicates the state in Venom for this transcode type.
    """

    STATE_UNKNOWN = "STATE_UNKNOWN"
    STATE_DONE = "STATE_DONE"
    STATE_NOT_APPLICABLE = "STATE_NOT_APPLICABLE"
    STATE_MISSING = "STATE_MISSING"
    STATE_DELETED = "STATE_DELETED"
    STATE_DIRTY = "STATE_DIRTY"
    STATE_OBSOLETE = "STATE_OBSOLETE"
    STATE_PENDING_PUBLICATION = "STATE_PENDING_PUBLICATION"
    STATE_FAILED = "STATE_FAILED"

    def visit(
        self,
        state_unknown: typing.Callable[[], T_Result],
        state_done: typing.Callable[[], T_Result],
        state_not_applicable: typing.Callable[[], T_Result],
        state_missing: typing.Callable[[], T_Result],
        state_deleted: typing.Callable[[], T_Result],
        state_dirty: typing.Callable[[], T_Result],
        state_obsolete: typing.Callable[[], T_Result],
        state_pending_publication: typing.Callable[[], T_Result],
        state_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_UNKNOWN:
            return state_unknown()
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_DONE:
            return state_done()
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_NOT_APPLICABLE:
            return state_not_applicable()
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_MISSING:
            return state_missing()
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_DELETED:
            return state_deleted()
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_DIRTY:
            return state_dirty()
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_OBSOLETE:
            return state_obsolete()
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_PENDING_PUBLICATION:
            return state_pending_publication()
        if self is ImageRepositoryApiItagSpecificMetadataState.STATE_FAILED:
            return state_failed()
