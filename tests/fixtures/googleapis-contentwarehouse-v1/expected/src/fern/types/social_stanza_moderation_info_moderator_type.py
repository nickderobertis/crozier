

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialStanzaModerationInfoModeratorType(enum.StrEnum):
    """
    Type of moderation. Semantically REQUIRED, http://go/required At write time, only ModeratorType.AUTO_MODERATOR is allowed. For all other cases, this information is inferred from the request at write time.
    """

    MODERATOR_TYPE_UNKNOWN = "MODERATOR_TYPE_UNKNOWN"
    SYSTEM = "SYSTEM"
    MODERATOR = "MODERATOR"
    SYSTEM_BADWORD_BLACKLIST = "SYSTEM_BADWORD_BLACKLIST"
    AUTO_MODERATOR = "AUTO_MODERATOR"

    def visit(
        self,
        moderator_type_unknown: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
        moderator: typing.Callable[[], T_Result],
        system_badword_blacklist: typing.Callable[[], T_Result],
        auto_moderator: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialStanzaModerationInfoModeratorType.MODERATOR_TYPE_UNKNOWN:
            return moderator_type_unknown()
        if self is SocialStanzaModerationInfoModeratorType.SYSTEM:
            return system()
        if self is SocialStanzaModerationInfoModeratorType.MODERATOR:
            return moderator()
        if self is SocialStanzaModerationInfoModeratorType.SYSTEM_BADWORD_BLACKLIST:
            return system_badword_blacklist()
        if self is SocialStanzaModerationInfoModeratorType.AUTO_MODERATOR:
            return auto_moderator()
