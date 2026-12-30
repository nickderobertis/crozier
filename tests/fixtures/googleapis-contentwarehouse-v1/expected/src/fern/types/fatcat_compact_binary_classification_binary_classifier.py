

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FatcatCompactBinaryClassificationBinaryClassifier(enum.StrEnum):
    """
    Either binary_classifier will be set, using the enum above, or binary_classifier_name will be set, if it is not one of the classifiers in the enum - never both.
    """

    BLOG = "BLOG"
    FORUM = "FORUM"
    LOGIN = "LOGIN"
    B2B_OK = "B2B_OK"
    IMAGES = "IMAGES"
    SOCIAL = "SOCIAL"
    PURCHASING_INTENT = "PURCHASING_INTENT"
    PORN = "PORN"
    ADULTISH = "ADULTISH"
    VIOLENCE_GORE = "VIOLENCE_GORE"
    GOSSIP = "GOSSIP"

    def visit(
        self,
        blog: typing.Callable[[], T_Result],
        forum: typing.Callable[[], T_Result],
        login: typing.Callable[[], T_Result],
        b2b_ok: typing.Callable[[], T_Result],
        images: typing.Callable[[], T_Result],
        social: typing.Callable[[], T_Result],
        purchasing_intent: typing.Callable[[], T_Result],
        porn: typing.Callable[[], T_Result],
        adultish: typing.Callable[[], T_Result],
        violence_gore: typing.Callable[[], T_Result],
        gossip: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FatcatCompactBinaryClassificationBinaryClassifier.BLOG:
            return blog()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.FORUM:
            return forum()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.LOGIN:
            return login()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.B2B_OK:
            return b2b_ok()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.IMAGES:
            return images()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.SOCIAL:
            return social()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.PURCHASING_INTENT:
            return purchasing_intent()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.PORN:
            return porn()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.ADULTISH:
            return adultish()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.VIOLENCE_GORE:
            return violence_gore()
        if self is FatcatCompactBinaryClassificationBinaryClassifier.GOSSIP:
            return gossip()
