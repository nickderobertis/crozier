

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetPublicationContactEmail(enum.StrEnum):
    EMI_LAB_OUTLOOK_COM = "emi.lab@outlook.com"

    def visit(self, emi_lab_outlook_com: typing.Callable[[], T_Result]) -> T_Result:
        if self is DatasetPublicationContactEmail.EMI_LAB_OUTLOOK_COM:
            return emi_lab_outlook_com()
