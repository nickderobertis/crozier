

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuditEntityType(enum.StrEnum):
    """
    The type of entity this audit is attached to
    """

    BOOKING = "BOOKING"
    RISK = "RISK"
    CLAUSE = "CLAUSE"
    REFERRAL = "REFERRAL"
    CUSTOMER = "CUSTOMER"
    OFFER = "OFFER"
    POLICY = "POLICY"
    ENDORSEMENT = "ENDORSEMENT"
    ORGANIZATION = "ORGANIZATION"
    USER = "USER"
    EMAIL_TEMPLATE = "EMAIL_TEMPLATE"

    def visit(
        self,
        booking: typing.Callable[[], T_Result],
        risk: typing.Callable[[], T_Result],
        clause: typing.Callable[[], T_Result],
        referral: typing.Callable[[], T_Result],
        customer: typing.Callable[[], T_Result],
        offer: typing.Callable[[], T_Result],
        policy: typing.Callable[[], T_Result],
        endorsement: typing.Callable[[], T_Result],
        organization: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
        email_template: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuditEntityType.BOOKING:
            return booking()
        if self is AuditEntityType.RISK:
            return risk()
        if self is AuditEntityType.CLAUSE:
            return clause()
        if self is AuditEntityType.REFERRAL:
            return referral()
        if self is AuditEntityType.CUSTOMER:
            return customer()
        if self is AuditEntityType.OFFER:
            return offer()
        if self is AuditEntityType.POLICY:
            return policy()
        if self is AuditEntityType.ENDORSEMENT:
            return endorsement()
        if self is AuditEntityType.ORGANIZATION:
            return organization()
        if self is AuditEntityType.USER:
            return user()
        if self is AuditEntityType.EMAIL_TEMPLATE:
            return email_template()
