

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamAbuseTypeId(enum.StrEnum):
    NONE = "NONE"
    OTHER_ABUSE = "OTHER_ABUSE"
    CHILD_PORN = "CHILD_PORN"
    PORNOGRAPHY = "PORNOGRAPHY"
    SPAM = "SPAM"
    PHISHING = "PHISHING"
    HATE = "HATE"
    TOS_OTHER = "TOS_OTHER"
    MALWARE = "MALWARE"
    MALICIOUS_JAVASCRIPT = "MALICIOUS_JAVASCRIPT"
    NOT_FAMILY_SAFE = "NOT_FAMILY_SAFE"
    IMPERSONATION = "IMPERSONATION"
    PEDOPHILIA = "PEDOPHILIA"
    PERSONAL_INFO = "PERSONAL_INFO"
    COPYRIGHT = "COPYRIGHT"
    HIGH_RISK = "HIGH_RISK"
    VIOLENCE = "VIOLENCE"
    UNSAFE_RACY = "UNSAFE_RACY"
    UNSAFE_OTHER = "UNSAFE_OTHER"
    FAKE_USER = "FAKE_USER"
    NAME_VIOLATION = "NAME_VIOLATION"
    PLUSONE_VIOLATION = "PLUSONE_VIOLATION"
    DEFAMATION = "DEFAMATION"
    TRADEMARK = "TRADEMARK"
    COURT_ORDER = "COURT_ORDER"
    GOVERNMENT_ORDER = "GOVERNMENT_ORDER"
    LOCAL_LAWS = "LOCAL_LAWS"
    PRIVACY = "PRIVACY"
    ES_BLACKLIST = "ES_BLACKLIST"
    ES_COMMENTS_BLACKLIST = "ES_COMMENTS_BLACKLIST"
    HARASSMENT = "HARASSMENT"
    COMPROMISED = "COMPROMISED"
    LOW_QUALITY = "LOW_QUALITY"
    API_VIOLATION = "API_VIOLATION"
    REGULATED = "REGULATED"
    CAROUSEL_FRAME_BLACKLIST = "CAROUSEL_FRAME_BLACKLIST"
    QUOTA_EXCEEDED = "QUOTA_EXCEEDED"
    FOUNTAIN_BLACKLIST = "FOUNTAIN_BLACKLIST"
    COPPA_REGULATED = "COPPA_REGULATED"
    DOXXING = "DOXXING"
    SOFT_HATE = "SOFT_HATE"
    SOFT_HARASSMENT = "SOFT_HARASSMENT"
    OBNOXIOUS = "OBNOXIOUS"
    UNWANTED = "UNWANTED"
    NOT_UNICORN_SAFE = "NOT_UNICORN_SAFE"
    FAKE_ENGAGEMENT = "FAKE_ENGAGEMENT"
    COUNTERFEIT = "COUNTERFEIT"
    CTM = "CTM"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        other_abuse: typing.Callable[[], T_Result],
        child_porn: typing.Callable[[], T_Result],
        pornography: typing.Callable[[], T_Result],
        spam: typing.Callable[[], T_Result],
        phishing: typing.Callable[[], T_Result],
        hate: typing.Callable[[], T_Result],
        tos_other: typing.Callable[[], T_Result],
        malware: typing.Callable[[], T_Result],
        malicious_javascript: typing.Callable[[], T_Result],
        not_family_safe: typing.Callable[[], T_Result],
        impersonation: typing.Callable[[], T_Result],
        pedophilia: typing.Callable[[], T_Result],
        personal_info: typing.Callable[[], T_Result],
        copyright: typing.Callable[[], T_Result],
        high_risk: typing.Callable[[], T_Result],
        violence: typing.Callable[[], T_Result],
        unsafe_racy: typing.Callable[[], T_Result],
        unsafe_other: typing.Callable[[], T_Result],
        fake_user: typing.Callable[[], T_Result],
        name_violation: typing.Callable[[], T_Result],
        plusone_violation: typing.Callable[[], T_Result],
        defamation: typing.Callable[[], T_Result],
        trademark: typing.Callable[[], T_Result],
        court_order: typing.Callable[[], T_Result],
        government_order: typing.Callable[[], T_Result],
        local_laws: typing.Callable[[], T_Result],
        privacy: typing.Callable[[], T_Result],
        es_blacklist: typing.Callable[[], T_Result],
        es_comments_blacklist: typing.Callable[[], T_Result],
        harassment: typing.Callable[[], T_Result],
        compromised: typing.Callable[[], T_Result],
        low_quality: typing.Callable[[], T_Result],
        api_violation: typing.Callable[[], T_Result],
        regulated: typing.Callable[[], T_Result],
        carousel_frame_blacklist: typing.Callable[[], T_Result],
        quota_exceeded: typing.Callable[[], T_Result],
        fountain_blacklist: typing.Callable[[], T_Result],
        coppa_regulated: typing.Callable[[], T_Result],
        doxxing: typing.Callable[[], T_Result],
        soft_hate: typing.Callable[[], T_Result],
        soft_harassment: typing.Callable[[], T_Result],
        obnoxious: typing.Callable[[], T_Result],
        unwanted: typing.Callable[[], T_Result],
        not_unicorn_safe: typing.Callable[[], T_Result],
        fake_engagement: typing.Callable[[], T_Result],
        counterfeit: typing.Callable[[], T_Result],
        ctm: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamAbuseTypeId.NONE:
            return none()
        if self is AbuseiamAbuseTypeId.OTHER_ABUSE:
            return other_abuse()
        if self is AbuseiamAbuseTypeId.CHILD_PORN:
            return child_porn()
        if self is AbuseiamAbuseTypeId.PORNOGRAPHY:
            return pornography()
        if self is AbuseiamAbuseTypeId.SPAM:
            return spam()
        if self is AbuseiamAbuseTypeId.PHISHING:
            return phishing()
        if self is AbuseiamAbuseTypeId.HATE:
            return hate()
        if self is AbuseiamAbuseTypeId.TOS_OTHER:
            return tos_other()
        if self is AbuseiamAbuseTypeId.MALWARE:
            return malware()
        if self is AbuseiamAbuseTypeId.MALICIOUS_JAVASCRIPT:
            return malicious_javascript()
        if self is AbuseiamAbuseTypeId.NOT_FAMILY_SAFE:
            return not_family_safe()
        if self is AbuseiamAbuseTypeId.IMPERSONATION:
            return impersonation()
        if self is AbuseiamAbuseTypeId.PEDOPHILIA:
            return pedophilia()
        if self is AbuseiamAbuseTypeId.PERSONAL_INFO:
            return personal_info()
        if self is AbuseiamAbuseTypeId.COPYRIGHT:
            return copyright()
        if self is AbuseiamAbuseTypeId.HIGH_RISK:
            return high_risk()
        if self is AbuseiamAbuseTypeId.VIOLENCE:
            return violence()
        if self is AbuseiamAbuseTypeId.UNSAFE_RACY:
            return unsafe_racy()
        if self is AbuseiamAbuseTypeId.UNSAFE_OTHER:
            return unsafe_other()
        if self is AbuseiamAbuseTypeId.FAKE_USER:
            return fake_user()
        if self is AbuseiamAbuseTypeId.NAME_VIOLATION:
            return name_violation()
        if self is AbuseiamAbuseTypeId.PLUSONE_VIOLATION:
            return plusone_violation()
        if self is AbuseiamAbuseTypeId.DEFAMATION:
            return defamation()
        if self is AbuseiamAbuseTypeId.TRADEMARK:
            return trademark()
        if self is AbuseiamAbuseTypeId.COURT_ORDER:
            return court_order()
        if self is AbuseiamAbuseTypeId.GOVERNMENT_ORDER:
            return government_order()
        if self is AbuseiamAbuseTypeId.LOCAL_LAWS:
            return local_laws()
        if self is AbuseiamAbuseTypeId.PRIVACY:
            return privacy()
        if self is AbuseiamAbuseTypeId.ES_BLACKLIST:
            return es_blacklist()
        if self is AbuseiamAbuseTypeId.ES_COMMENTS_BLACKLIST:
            return es_comments_blacklist()
        if self is AbuseiamAbuseTypeId.HARASSMENT:
            return harassment()
        if self is AbuseiamAbuseTypeId.COMPROMISED:
            return compromised()
        if self is AbuseiamAbuseTypeId.LOW_QUALITY:
            return low_quality()
        if self is AbuseiamAbuseTypeId.API_VIOLATION:
            return api_violation()
        if self is AbuseiamAbuseTypeId.REGULATED:
            return regulated()
        if self is AbuseiamAbuseTypeId.CAROUSEL_FRAME_BLACKLIST:
            return carousel_frame_blacklist()
        if self is AbuseiamAbuseTypeId.QUOTA_EXCEEDED:
            return quota_exceeded()
        if self is AbuseiamAbuseTypeId.FOUNTAIN_BLACKLIST:
            return fountain_blacklist()
        if self is AbuseiamAbuseTypeId.COPPA_REGULATED:
            return coppa_regulated()
        if self is AbuseiamAbuseTypeId.DOXXING:
            return doxxing()
        if self is AbuseiamAbuseTypeId.SOFT_HATE:
            return soft_hate()
        if self is AbuseiamAbuseTypeId.SOFT_HARASSMENT:
            return soft_harassment()
        if self is AbuseiamAbuseTypeId.OBNOXIOUS:
            return obnoxious()
        if self is AbuseiamAbuseTypeId.UNWANTED:
            return unwanted()
        if self is AbuseiamAbuseTypeId.NOT_UNICORN_SAFE:
            return not_unicorn_safe()
        if self is AbuseiamAbuseTypeId.FAKE_ENGAGEMENT:
            return fake_engagement()
        if self is AbuseiamAbuseTypeId.COUNTERFEIT:
            return counterfeit()
        if self is AbuseiamAbuseTypeId.CTM:
            return ctm()
