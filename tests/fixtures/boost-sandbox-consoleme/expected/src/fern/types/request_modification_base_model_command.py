

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RequestModificationBaseModelCommand(enum.StrEnum):
    ADD_COMMENT = "add_comment"
    APPROVE_REQUEST = "approve_request"
    REJECT_REQUEST = "reject_request"
    CANCEL_REQUEST = "cancel_request"
    APPLY_CHANGE = "apply_change"
    UPDATE_CHANGE = "update_change"
    CANCEL_CHANGE = "cancel_change"
    MOVE_BACK_TO_PENDING = "move_back_to_pending"

    def visit(
        self,
        add_comment: typing.Callable[[], T_Result],
        approve_request: typing.Callable[[], T_Result],
        reject_request: typing.Callable[[], T_Result],
        cancel_request: typing.Callable[[], T_Result],
        apply_change: typing.Callable[[], T_Result],
        update_change: typing.Callable[[], T_Result],
        cancel_change: typing.Callable[[], T_Result],
        move_back_to_pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RequestModificationBaseModelCommand.ADD_COMMENT:
            return add_comment()
        if self is RequestModificationBaseModelCommand.APPROVE_REQUEST:
            return approve_request()
        if self is RequestModificationBaseModelCommand.REJECT_REQUEST:
            return reject_request()
        if self is RequestModificationBaseModelCommand.CANCEL_REQUEST:
            return cancel_request()
        if self is RequestModificationBaseModelCommand.APPLY_CHANGE:
            return apply_change()
        if self is RequestModificationBaseModelCommand.UPDATE_CHANGE:
            return update_change()
        if self is RequestModificationBaseModelCommand.CANCEL_CHANGE:
            return cancel_change()
        if self is RequestModificationBaseModelCommand.MOVE_BACK_TO_PENDING:
            return move_back_to_pending()
