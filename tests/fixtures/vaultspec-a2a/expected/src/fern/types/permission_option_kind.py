

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PermissionOptionKind(enum.StrEnum):
    """
    User permission response options (mirrors ACP PermissionOption.kind).

    Values:
        ALLOW_ONCE: Allow the tool call this time only.
        ALLOW_ALWAYS: Allow all future invocations of this tool without prompting.
        REJECT_ONCE: Deny the tool call this time only.
        REJECT_ALWAYS: Deny all future invocations of this tool without prompting.
    """

    ALLOW_ONCE = "allow_once"
    ALLOW_ALWAYS = "allow_always"
    REJECT_ONCE = "reject_once"
    REJECT_ALWAYS = "reject_always"

    def visit(
        self,
        allow_once: typing.Callable[[], T_Result],
        allow_always: typing.Callable[[], T_Result],
        reject_once: typing.Callable[[], T_Result],
        reject_always: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PermissionOptionKind.ALLOW_ONCE:
            return allow_once()
        if self is PermissionOptionKind.ALLOW_ALWAYS:
            return allow_always()
        if self is PermissionOptionKind.REJECT_ONCE:
            return reject_once()
        if self is PermissionOptionKind.REJECT_ALWAYS:
            return reject_always()
