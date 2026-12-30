

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreExistenceProtoRemovedReason(enum.StrEnum):
    """
    Structured reason why the feature is marked as removed. Relevant only when removed == true.
    """

    UNKNOWN = "UNKNOWN"
    BOGUS = "BOGUS"
    PRIVATE = "PRIVATE"
    PRIVATE_MUST_PURGE = "PRIVATE_MUST_PURGE"
    SPAM = "SPAM"
    UNSUPPORTED = "UNSUPPORTED"
    PENDING = "PENDING"
    DUPLICATE = "DUPLICATE"
    OLD_SCHEMA = "OLD_SCHEMA"
    REPLACED = "REPLACED"
    ROLLED_BACK = "ROLLED_BACK"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        bogus: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
        private_must_purge: typing.Callable[[], T_Result],
        spam: typing.Callable[[], T_Result],
        unsupported: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        duplicate: typing.Callable[[], T_Result],
        old_schema: typing.Callable[[], T_Result],
        replaced: typing.Callable[[], T_Result],
        rolled_back: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreExistenceProtoRemovedReason.UNKNOWN:
            return unknown()
        if self is GeostoreExistenceProtoRemovedReason.BOGUS:
            return bogus()
        if self is GeostoreExistenceProtoRemovedReason.PRIVATE:
            return private()
        if self is GeostoreExistenceProtoRemovedReason.PRIVATE_MUST_PURGE:
            return private_must_purge()
        if self is GeostoreExistenceProtoRemovedReason.SPAM:
            return spam()
        if self is GeostoreExistenceProtoRemovedReason.UNSUPPORTED:
            return unsupported()
        if self is GeostoreExistenceProtoRemovedReason.PENDING:
            return pending()
        if self is GeostoreExistenceProtoRemovedReason.DUPLICATE:
            return duplicate()
        if self is GeostoreExistenceProtoRemovedReason.OLD_SCHEMA:
            return old_schema()
        if self is GeostoreExistenceProtoRemovedReason.REPLACED:
            return replaced()
        if self is GeostoreExistenceProtoRemovedReason.ROLLED_BACK:
            return rolled_back()
