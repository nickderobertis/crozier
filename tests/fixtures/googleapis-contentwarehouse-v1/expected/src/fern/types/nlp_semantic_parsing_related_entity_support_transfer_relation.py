

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingRelatedEntitySupportTransferRelation(enum.StrEnum):
    """
    Denotes whether or not there was support transfer between the two entities.
    """

    NO_SUPPORT_TRANSFER = "NO_SUPPORT_TRANSFER"
    SUPPORT_TRANSFER_TARGET = "SUPPORT_TRANSFER_TARGET"
    SUPPORT_TRANSFER_SOURCE = "SUPPORT_TRANSFER_SOURCE"
    MENTION_TRANSFER_TARGET = "MENTION_TRANSFER_TARGET"
    MENTION_TRANSFER_SOURCE = "MENTION_TRANSFER_SOURCE"
    SUPPORT_SHARE_TARGET = "SUPPORT_SHARE_TARGET"
    SUPPORT_SHARE_SOURCE = "SUPPORT_SHARE_SOURCE"

    def visit(
        self,
        no_support_transfer: typing.Callable[[], T_Result],
        support_transfer_target: typing.Callable[[], T_Result],
        support_transfer_source: typing.Callable[[], T_Result],
        mention_transfer_target: typing.Callable[[], T_Result],
        mention_transfer_source: typing.Callable[[], T_Result],
        support_share_target: typing.Callable[[], T_Result],
        support_share_source: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingRelatedEntitySupportTransferRelation.NO_SUPPORT_TRANSFER:
            return no_support_transfer()
        if self is NlpSemanticParsingRelatedEntitySupportTransferRelation.SUPPORT_TRANSFER_TARGET:
            return support_transfer_target()
        if self is NlpSemanticParsingRelatedEntitySupportTransferRelation.SUPPORT_TRANSFER_SOURCE:
            return support_transfer_source()
        if self is NlpSemanticParsingRelatedEntitySupportTransferRelation.MENTION_TRANSFER_TARGET:
            return mention_transfer_target()
        if self is NlpSemanticParsingRelatedEntitySupportTransferRelation.MENTION_TRANSFER_SOURCE:
            return mention_transfer_source()
        if self is NlpSemanticParsingRelatedEntitySupportTransferRelation.SUPPORT_SHARE_TARGET:
            return support_share_target()
        if self is NlpSemanticParsingRelatedEntitySupportTransferRelation.SUPPORT_SHARE_SOURCE:
            return support_share_source()
