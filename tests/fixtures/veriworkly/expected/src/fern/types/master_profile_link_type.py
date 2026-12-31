

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MasterProfileLinkType(enum.StrEnum):
    GITHUB = "github"
    LINKEDIN = "linkedin"
    DRIBBBLE = "dribbble"
    TWITTER = "twitter"
    PORTFOLIO = "portfolio"
    BEHANCE = "behance"
    MEDIUM = "medium"
    YOUTUBE = "youtube"
    CUSTOM = "custom"

    def visit(
        self,
        github: typing.Callable[[], T_Result],
        linkedin: typing.Callable[[], T_Result],
        dribbble: typing.Callable[[], T_Result],
        twitter: typing.Callable[[], T_Result],
        portfolio: typing.Callable[[], T_Result],
        behance: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MasterProfileLinkType.GITHUB:
            return github()
        if self is MasterProfileLinkType.LINKEDIN:
            return linkedin()
        if self is MasterProfileLinkType.DRIBBBLE:
            return dribbble()
        if self is MasterProfileLinkType.TWITTER:
            return twitter()
        if self is MasterProfileLinkType.PORTFOLIO:
            return portfolio()
        if self is MasterProfileLinkType.BEHANCE:
            return behance()
        if self is MasterProfileLinkType.MEDIUM:
            return medium()
        if self is MasterProfileLinkType.YOUTUBE:
            return youtube()
        if self is MasterProfileLinkType.CUSTOM:
            return custom()
