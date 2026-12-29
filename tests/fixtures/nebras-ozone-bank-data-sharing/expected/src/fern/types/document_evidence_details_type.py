

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentEvidenceDetailsType(enum.StrEnum):
    """
    The type of document used for evidence checking
    """

    PASSPORT = "passport"
    DRIVING_PERMIT = "driving_permit"
    IDCARD = "idcard"
    RESIDENCE_PERMIT = "residence_permit"
    EMIRATES_ID = "emirates_id"

    def visit(
        self,
        passport: typing.Callable[[], T_Result],
        driving_permit: typing.Callable[[], T_Result],
        idcard: typing.Callable[[], T_Result],
        residence_permit: typing.Callable[[], T_Result],
        emirates_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentEvidenceDetailsType.PASSPORT:
            return passport()
        if self is DocumentEvidenceDetailsType.DRIVING_PERMIT:
            return driving_permit()
        if self is DocumentEvidenceDetailsType.IDCARD:
            return idcard()
        if self is DocumentEvidenceDetailsType.RESIDENCE_PERMIT:
            return residence_permit()
        if self is DocumentEvidenceDetailsType.EMIRATES_ID:
            return emirates_id()
