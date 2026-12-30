

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoBirthdayDecorationBirthdayDecorationVisibility(enum.StrEnum):
    BIRTHDAY_DECORATION_VISIBILITY_UNSPECIFIED = "BIRTHDAY_DECORATION_VISIBILITY_UNSPECIFIED"
    BIRTHDAY_DECORATION_VISIBILITY_NONE = "BIRTHDAY_DECORATION_VISIBILITY_NONE"
    BIRTHDAY_DECORATION_VISIBILITY_SAME_AS_BIRTHDAY_VISIBILITY = (
        "BIRTHDAY_DECORATION_VISIBILITY_SAME_AS_BIRTHDAY_VISIBILITY"
    )

    def visit(
        self,
        birthday_decoration_visibility_unspecified: typing.Callable[[], T_Result],
        birthday_decoration_visibility_none: typing.Callable[[], T_Result],
        birthday_decoration_visibility_same_as_birthday_visibility: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is SocialGraphApiProtoBirthdayDecorationBirthdayDecorationVisibility.BIRTHDAY_DECORATION_VISIBILITY_UNSPECIFIED
        ):
            return birthday_decoration_visibility_unspecified()
        if (
            self
            is SocialGraphApiProtoBirthdayDecorationBirthdayDecorationVisibility.BIRTHDAY_DECORATION_VISIBILITY_NONE
        ):
            return birthday_decoration_visibility_none()
        if (
            self
            is SocialGraphApiProtoBirthdayDecorationBirthdayDecorationVisibility.BIRTHDAY_DECORATION_VISIBILITY_SAME_AS_BIRTHDAY_VISIBILITY
        ):
            return birthday_decoration_visibility_same_as_birthday_visibility()
