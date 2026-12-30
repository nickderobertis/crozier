

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VideoStreamPlaylistRequestQ(enum.StrEnum):
    ORIGINAL = "original"
    ONE_THOUSAND_EIGHTY_P = "1080p"
    SEVEN_HUNDRED_TWENTY_P = "720p"
    FOUR_HUNDRED_EIGHTY_P = "480p"

    def visit(
        self,
        original: typing.Callable[[], T_Result],
        one_thousand_eighty_p: typing.Callable[[], T_Result],
        seven_hundred_twenty_p: typing.Callable[[], T_Result],
        four_hundred_eighty_p: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoStreamPlaylistRequestQ.ORIGINAL:
            return original()
        if self is VideoStreamPlaylistRequestQ.ONE_THOUSAND_EIGHTY_P:
            return one_thousand_eighty_p()
        if self is VideoStreamPlaylistRequestQ.SEVEN_HUNDRED_TWENTY_P:
            return seven_hundred_twenty_p()
        if self is VideoStreamPlaylistRequestQ.FOUR_HUNDRED_EIGHTY_P:
            return four_hundred_eighty_p()
