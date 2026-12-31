

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1AtsApplicationsIdRequestDisqualifiedReason(enum.StrEnum):
    NOT_A_FIT = "not_a_fit"
    SELF_DISQUALIFIED = "self_disqualified"
    SALARY = "salary"
    OTHER_REASON = "other_reason"
    UNDERQUALIFIED = "underqualified"
    OFFER_NOT_ACCEPTED = "offer_not_accepted"
    OTHER_OFFER = "other_offer"
    NO_RESPONSE = "no_response"

    def visit(
        self,
        not_a_fit: typing.Callable[[], T_Result],
        self_disqualified: typing.Callable[[], T_Result],
        salary: typing.Callable[[], T_Result],
        other_reason: typing.Callable[[], T_Result],
        underqualified: typing.Callable[[], T_Result],
        offer_not_accepted: typing.Callable[[], T_Result],
        other_offer: typing.Callable[[], T_Result],
        no_response: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutV1AtsApplicationsIdRequestDisqualifiedReason.NOT_A_FIT:
            return not_a_fit()
        if self is PutV1AtsApplicationsIdRequestDisqualifiedReason.SELF_DISQUALIFIED:
            return self_disqualified()
        if self is PutV1AtsApplicationsIdRequestDisqualifiedReason.SALARY:
            return salary()
        if self is PutV1AtsApplicationsIdRequestDisqualifiedReason.OTHER_REASON:
            return other_reason()
        if self is PutV1AtsApplicationsIdRequestDisqualifiedReason.UNDERQUALIFIED:
            return underqualified()
        if self is PutV1AtsApplicationsIdRequestDisqualifiedReason.OFFER_NOT_ACCEPTED:
            return offer_not_accepted()
        if self is PutV1AtsApplicationsIdRequestDisqualifiedReason.OTHER_OFFER:
            return other_offer()
        if self is PutV1AtsApplicationsIdRequestDisqualifiedReason.NO_RESPONSE:
            return no_response()
