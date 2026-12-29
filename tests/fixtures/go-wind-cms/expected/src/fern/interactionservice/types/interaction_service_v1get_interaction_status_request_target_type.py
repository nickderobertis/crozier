

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class InteractionServiceV1GetInteractionStatusRequestTargetType(enum.StrEnum):
    TARGET_TYPE_UNSPECIFIED = "TARGET_TYPE_UNSPECIFIED"
    TARGET_TYPE_POST = "TARGET_TYPE_POST"
    TARGET_TYPE_COMMENT = "TARGET_TYPE_COMMENT"

    def visit(
        self,
        target_type_unspecified: typing.Callable[[], T_Result],
        target_type_post: typing.Callable[[], T_Result],
        target_type_comment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InteractionServiceV1GetInteractionStatusRequestTargetType.TARGET_TYPE_UNSPECIFIED:
            return target_type_unspecified()
        if self is InteractionServiceV1GetInteractionStatusRequestTargetType.TARGET_TYPE_POST:
            return target_type_post()
        if self is InteractionServiceV1GetInteractionStatusRequestTargetType.TARGET_TYPE_COMMENT:
            return target_type_comment()
