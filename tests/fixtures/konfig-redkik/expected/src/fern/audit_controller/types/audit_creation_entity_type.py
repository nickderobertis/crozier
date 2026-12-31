

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AuditCreationEntityType(enum.StrEnum):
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
        if self is AuditCreationEntityType.BOOKING:
            return booking()
        if self is AuditCreationEntityType.RISK:
            return risk()
        if self is AuditCreationEntityType.CLAUSE:
            return clause()
        if self is AuditCreationEntityType.REFERRAL:
            return referral()
        if self is AuditCreationEntityType.CUSTOMER:
            return customer()
        if self is AuditCreationEntityType.OFFER:
            return offer()
        if self is AuditCreationEntityType.POLICY:
            return policy()
        if self is AuditCreationEntityType.ENDORSEMENT:
            return endorsement()
        if self is AuditCreationEntityType.ORGANIZATION:
            return organization()
        if self is AuditCreationEntityType.USER:
            return user()
        if self is AuditCreationEntityType.EMAIL_TEMPLATE:
            return email_template()
