

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeCommentsApiCommentRestrictionIssuerIssuer(enum.StrEnum):
    ISSUER_UNSPECIFIED = "ISSUER_UNSPECIFIED"
    GLOBAL = "GLOBAL"
    TNS = "TNS"
    CHANNEL_OWNER = "CHANNEL_OWNER"
    CHANNEL_MODERATOR = "CHANNEL_MODERATOR"
    CHANNEL_SETTINGS = "CHANNEL_SETTINGS"
    AUTOMOD = "AUTOMOD"
    EXPIRY_JOBS = "EXPIRY_JOBS"

    def visit(
        self,
        issuer_unspecified: typing.Callable[[], T_Result],
        global_: typing.Callable[[], T_Result],
        tns: typing.Callable[[], T_Result],
        channel_owner: typing.Callable[[], T_Result],
        channel_moderator: typing.Callable[[], T_Result],
        channel_settings: typing.Callable[[], T_Result],
        automod: typing.Callable[[], T_Result],
        expiry_jobs: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeCommentsApiCommentRestrictionIssuerIssuer.ISSUER_UNSPECIFIED:
            return issuer_unspecified()
        if self is YoutubeCommentsApiCommentRestrictionIssuerIssuer.GLOBAL:
            return global_()
        if self is YoutubeCommentsApiCommentRestrictionIssuerIssuer.TNS:
            return tns()
        if self is YoutubeCommentsApiCommentRestrictionIssuerIssuer.CHANNEL_OWNER:
            return channel_owner()
        if self is YoutubeCommentsApiCommentRestrictionIssuerIssuer.CHANNEL_MODERATOR:
            return channel_moderator()
        if self is YoutubeCommentsApiCommentRestrictionIssuerIssuer.CHANNEL_SETTINGS:
            return channel_settings()
        if self is YoutubeCommentsApiCommentRestrictionIssuerIssuer.AUTOMOD:
            return automod()
        if self is YoutubeCommentsApiCommentRestrictionIssuerIssuer.EXPIRY_JOBS:
            return expiry_jobs()
