

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeChargeBearerType1Code(enum.StrEnum):
    """
    Specifies which party/parties will bear the charges associated with the processing of the payment transaction.
    """

    BORNE_BY_CREDITOR = "BorneByCreditor"
    BORNE_BY_DEBTOR = "BorneByDebtor"
    SHARED = "Shared"

    def visit(
        self,
        borne_by_creditor: typing.Callable[[], T_Result],
        borne_by_debtor: typing.Callable[[], T_Result],
        shared: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeChargeBearerType1Code.BORNE_BY_CREDITOR:
            return borne_by_creditor()
        if self is AeChargeBearerType1Code.BORNE_BY_DEBTOR:
            return borne_by_debtor()
        if self is AeChargeBearerType1Code.SHARED:
            return shared()
