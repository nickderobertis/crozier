

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickCardMetadataCardCategory(enum.StrEnum):
    """
    Declares a preference for how this card should be packed in MSCR. All cards in a response must correspond to a single category. As a result, cards may be dropped from the response if this field is set. Any card that does not match the category of the card with the highest priority in the response will be dropped.
    """

    DEFAULT = "DEFAULT"
    ANSWER = "ANSWER"
    KNOWLEDGE = "KNOWLEDGE"
    HOMEPAGE = "HOMEPAGE"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        answer: typing.Callable[[], T_Result],
        knowledge: typing.Callable[[], T_Result],
        homepage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickCardMetadataCardCategory.DEFAULT:
            return default()
        if self is EnterpriseTopazSidekickCardMetadataCardCategory.ANSWER:
            return answer()
        if self is EnterpriseTopazSidekickCardMetadataCardCategory.KNOWLEDGE:
            return knowledge()
        if self is EnterpriseTopazSidekickCardMetadataCardCategory.HOMEPAGE:
            return homepage()
