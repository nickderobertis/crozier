

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignUpTypeEnum(enum.StrEnum):
    """
    * `NO_INVITE` - No Invite
    * `INVITE_EMAIL` - Invite Email
    * `INVITE_LINK` - Invite Link
    """

    NO_INVITE = "NO_INVITE"
    INVITE_EMAIL = "INVITE_EMAIL"
    INVITE_LINK = "INVITE_LINK"

    def visit(
        self,
        no_invite: typing.Callable[[], T_Result],
        invite_email: typing.Callable[[], T_Result],
        invite_link: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignUpTypeEnum.NO_INVITE:
            return no_invite()
        if self is SignUpTypeEnum.INVITE_EMAIL:
            return invite_email()
        if self is SignUpTypeEnum.INVITE_LINK:
            return invite_link()
