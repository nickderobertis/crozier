

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClassifierPornSiteDataVersionedScoreSiteRuleItem(enum.StrEnum):
    HIGH_PORN_FRACTION_RULE = "HIGH_PORN_FRACTION_RULE"
    DEPRECATED_USER_GENERATED_CONTENT_RULE = "DEPRECATED_USER_GENERATED_CONTENT_RULE"
    DEPRECATED_SITES_WITH_IGNORED_SCORES_LIST = "DEPRECATED_SITES_WITH_IGNORED_SCORES_LIST"

    def visit(
        self,
        high_porn_fraction_rule: typing.Callable[[], T_Result],
        deprecated_user_generated_content_rule: typing.Callable[[], T_Result],
        deprecated_sites_with_ignored_scores_list: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClassifierPornSiteDataVersionedScoreSiteRuleItem.HIGH_PORN_FRACTION_RULE:
            return high_porn_fraction_rule()
        if self is ClassifierPornSiteDataVersionedScoreSiteRuleItem.DEPRECATED_USER_GENERATED_CONTENT_RULE:
            return deprecated_user_generated_content_rule()
        if self is ClassifierPornSiteDataVersionedScoreSiteRuleItem.DEPRECATED_SITES_WITH_IGNORED_SCORES_LIST:
            return deprecated_sites_with_ignored_scores_list()
