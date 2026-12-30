

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeCommentsApiCommentRestrictionReasonReason(enum.StrEnum):
    REASON_UNSPECIFIED = "REASON_UNSPECIFIED"
    OTHER_ABUSE = "OTHER_ABUSE"
    CHILD_PORN = "CHILD_PORN"
    COPYRIGHT = "COPYRIGHT"
    COUNTERFEIT = "COUNTERFEIT"
    COURT_ORDER = "COURT_ORDER"
    CTM = "CTM"
    DANGEROUS = "DANGEROUS"
    DEFAMATION = "DEFAMATION"
    EATING_DISORDERS = "EATING_DISORDERS"
    GOVERNMENT_ORDER = "GOVERNMENT_ORDER"
    HARASSMENT = "HARASSMENT"
    HATE = "HATE"
    IMPERSONATION = "IMPERSONATION"
    LOCAL_LAWS = "LOCAL_LAWS"
    LOW_QUALITY = "LOW_QUALITY"
    LOW_QUALITY_HIGH_RECALL = "LOW_QUALITY_HIGH_RECALL"
    MALWARE = "MALWARE"
    MISLEADING = "MISLEADING"
    PEDOPHILIA = "PEDOPHILIA"
    PHISHING = "PHISHING"
    PORNOGRAPHY = "PORNOGRAPHY"
    PRIVACY = "PRIVACY"
    QUOTA_EXCEEDED = "QUOTA_EXCEEDED"
    REGULATED = "REGULATED"
    SPAM = "SPAM"
    SUICIDE_AND_SELF_HARM = "SUICIDE_AND_SELF_HARM"
    TRADEMARK = "TRADEMARK"
    UNSAFE_RACY = "UNSAFE_RACY"
    UNWANTED_SOFTWARE = "UNWANTED_SOFTWARE"
    UNWANTED_CONTENT = "UNWANTED_CONTENT"
    VIOLENCE = "VIOLENCE"
    VIOLENT_EXTREMISM = "VIOLENT_EXTREMISM"
    BLOCKED_LINKS = "BLOCKED_LINKS"
    BLOCKED_WORDS = "BLOCKED_WORDS"
    ENABLED_HOLD_ALL = "ENABLED_HOLD_ALL"
    HIDDEN_USER_LIST = "HIDDEN_USER_LIST"
    PRIVILEGED_USER_REJECTED = "PRIVILEGED_USER_REJECTED"
    ABOVE_REJECT_INAPPROPRIATE_SCORE = "ABOVE_REJECT_INAPPROPRIATE_SCORE"
    TOO_MANY_BAD_CHARS = "TOO_MANY_BAD_CHARS"
    EXPIRED_FOR_REVIEW = "EXPIRED_FOR_REVIEW"

    def visit(
        self,
        reason_unspecified: typing.Callable[[], T_Result],
        other_abuse: typing.Callable[[], T_Result],
        child_porn: typing.Callable[[], T_Result],
        copyright: typing.Callable[[], T_Result],
        counterfeit: typing.Callable[[], T_Result],
        court_order: typing.Callable[[], T_Result],
        ctm: typing.Callable[[], T_Result],
        dangerous: typing.Callable[[], T_Result],
        defamation: typing.Callable[[], T_Result],
        eating_disorders: typing.Callable[[], T_Result],
        government_order: typing.Callable[[], T_Result],
        harassment: typing.Callable[[], T_Result],
        hate: typing.Callable[[], T_Result],
        impersonation: typing.Callable[[], T_Result],
        local_laws: typing.Callable[[], T_Result],
        low_quality: typing.Callable[[], T_Result],
        low_quality_high_recall: typing.Callable[[], T_Result],
        malware: typing.Callable[[], T_Result],
        misleading: typing.Callable[[], T_Result],
        pedophilia: typing.Callable[[], T_Result],
        phishing: typing.Callable[[], T_Result],
        pornography: typing.Callable[[], T_Result],
        privacy: typing.Callable[[], T_Result],
        quota_exceeded: typing.Callable[[], T_Result],
        regulated: typing.Callable[[], T_Result],
        spam: typing.Callable[[], T_Result],
        suicide_and_self_harm: typing.Callable[[], T_Result],
        trademark: typing.Callable[[], T_Result],
        unsafe_racy: typing.Callable[[], T_Result],
        unwanted_software: typing.Callable[[], T_Result],
        unwanted_content: typing.Callable[[], T_Result],
        violence: typing.Callable[[], T_Result],
        violent_extremism: typing.Callable[[], T_Result],
        blocked_links: typing.Callable[[], T_Result],
        blocked_words: typing.Callable[[], T_Result],
        enabled_hold_all: typing.Callable[[], T_Result],
        hidden_user_list: typing.Callable[[], T_Result],
        privileged_user_rejected: typing.Callable[[], T_Result],
        above_reject_inappropriate_score: typing.Callable[[], T_Result],
        too_many_bad_chars: typing.Callable[[], T_Result],
        expired_for_review: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.REASON_UNSPECIFIED:
            return reason_unspecified()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.OTHER_ABUSE:
            return other_abuse()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.CHILD_PORN:
            return child_porn()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.COPYRIGHT:
            return copyright()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.COUNTERFEIT:
            return counterfeit()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.COURT_ORDER:
            return court_order()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.CTM:
            return ctm()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.DANGEROUS:
            return dangerous()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.DEFAMATION:
            return defamation()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.EATING_DISORDERS:
            return eating_disorders()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.GOVERNMENT_ORDER:
            return government_order()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.HARASSMENT:
            return harassment()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.HATE:
            return hate()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.IMPERSONATION:
            return impersonation()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.LOCAL_LAWS:
            return local_laws()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.LOW_QUALITY:
            return low_quality()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.LOW_QUALITY_HIGH_RECALL:
            return low_quality_high_recall()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.MALWARE:
            return malware()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.MISLEADING:
            return misleading()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.PEDOPHILIA:
            return pedophilia()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.PHISHING:
            return phishing()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.PORNOGRAPHY:
            return pornography()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.PRIVACY:
            return privacy()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.QUOTA_EXCEEDED:
            return quota_exceeded()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.REGULATED:
            return regulated()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.SPAM:
            return spam()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.SUICIDE_AND_SELF_HARM:
            return suicide_and_self_harm()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.TRADEMARK:
            return trademark()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.UNSAFE_RACY:
            return unsafe_racy()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.UNWANTED_SOFTWARE:
            return unwanted_software()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.UNWANTED_CONTENT:
            return unwanted_content()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.VIOLENCE:
            return violence()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.VIOLENT_EXTREMISM:
            return violent_extremism()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.BLOCKED_LINKS:
            return blocked_links()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.BLOCKED_WORDS:
            return blocked_words()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.ENABLED_HOLD_ALL:
            return enabled_hold_all()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.HIDDEN_USER_LIST:
            return hidden_user_list()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.PRIVILEGED_USER_REJECTED:
            return privileged_user_rejected()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.ABOVE_REJECT_INAPPROPRIATE_SCORE:
            return above_reject_inappropriate_score()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.TOO_MANY_BAD_CHARS:
            return too_many_bad_chars()
        if self is YoutubeCommentsApiCommentRestrictionReasonReason.EXPIRED_FOR_REVIEW:
            return expired_for_review()
