

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IdentifierType(enum.StrEnum):
    """
    The bank account ID type.
    """

    BANK_CODE = "BANK_CODE"
    BI_CODE = "BI_CODE"
    BRANCH_CODE = "BRANCH_CODE"
    ROUTING_NUMBER1 = "ROUTING_NUMBER_1"
    ROUTING_NUMBER2 = "ROUTING_NUMBER_2"
    ROUTING_NUMBER3 = "ROUTING_NUMBER_3"
    SWIFT_CODE = "SWIFT_CODE"
    INTERMEDIARY_SWIFT_CODE = "INTERMEDIARY_SWIFT_CODE"
    BBAN = "BBAN"
    BBAN_ENCRYPTED = "BBAN_ENCRYPTED"
    BBAN_HMAC = "BBAN_HMAC"
    AGGREGATOR_YODLEE = "AGGREGATOR_YODLEE"

    def visit(
        self,
        bank_code: typing.Callable[[], T_Result],
        bi_code: typing.Callable[[], T_Result],
        branch_code: typing.Callable[[], T_Result],
        routing_number1: typing.Callable[[], T_Result],
        routing_number2: typing.Callable[[], T_Result],
        routing_number3: typing.Callable[[], T_Result],
        swift_code: typing.Callable[[], T_Result],
        intermediary_swift_code: typing.Callable[[], T_Result],
        bban: typing.Callable[[], T_Result],
        bban_encrypted: typing.Callable[[], T_Result],
        bban_hmac: typing.Callable[[], T_Result],
        aggregator_yodlee: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IdentifierType.BANK_CODE:
            return bank_code()
        if self is IdentifierType.BI_CODE:
            return bi_code()
        if self is IdentifierType.BRANCH_CODE:
            return branch_code()
        if self is IdentifierType.ROUTING_NUMBER1:
            return routing_number1()
        if self is IdentifierType.ROUTING_NUMBER2:
            return routing_number2()
        if self is IdentifierType.ROUTING_NUMBER3:
            return routing_number3()
        if self is IdentifierType.SWIFT_CODE:
            return swift_code()
        if self is IdentifierType.INTERMEDIARY_SWIFT_CODE:
            return intermediary_swift_code()
        if self is IdentifierType.BBAN:
            return bban()
        if self is IdentifierType.BBAN_ENCRYPTED:
            return bban_encrypted()
        if self is IdentifierType.BBAN_HMAC:
            return bban_hmac()
        if self is IdentifierType.AGGREGATOR_YODLEE:
            return aggregator_yodlee()
