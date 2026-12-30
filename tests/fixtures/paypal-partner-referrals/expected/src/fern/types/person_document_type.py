

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PersonDocumentType(enum.StrEnum):
    """
    The type of documents.
    """

    SOCIAL_SECURITY_NUMBER = "SOCIAL_SECURITY_NUMBER"
    EMPLOYMENT_IDENTIFICATION_NUMBER = "EMPLOYMENT_IDENTIFICATION_NUMBER"
    TAX_IDENTIFICATION_NUMBER = "TAX_IDENTIFICATION_NUMBER"
    PASSPORT_NUMBER = "PASSPORT_NUMBER"
    PENSION_FUND_ID = "PENSION_FUND_ID"
    MEDICAL_INSURANCE_ID = "MEDICAL_INSURANCE_ID"
    CNPJ = "CNPJ"
    CPF = "CPF"
    PAN = "PAN"
    NATIONAL_ID_CARD = "NATIONAL_ID_CARD"

    def visit(
        self,
        social_security_number: typing.Callable[[], T_Result],
        employment_identification_number: typing.Callable[[], T_Result],
        tax_identification_number: typing.Callable[[], T_Result],
        passport_number: typing.Callable[[], T_Result],
        pension_fund_id: typing.Callable[[], T_Result],
        medical_insurance_id: typing.Callable[[], T_Result],
        cnpj: typing.Callable[[], T_Result],
        cpf: typing.Callable[[], T_Result],
        pan: typing.Callable[[], T_Result],
        national_id_card: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PersonDocumentType.SOCIAL_SECURITY_NUMBER:
            return social_security_number()
        if self is PersonDocumentType.EMPLOYMENT_IDENTIFICATION_NUMBER:
            return employment_identification_number()
        if self is PersonDocumentType.TAX_IDENTIFICATION_NUMBER:
            return tax_identification_number()
        if self is PersonDocumentType.PASSPORT_NUMBER:
            return passport_number()
        if self is PersonDocumentType.PENSION_FUND_ID:
            return pension_fund_id()
        if self is PersonDocumentType.MEDICAL_INSURANCE_ID:
            return medical_insurance_id()
        if self is PersonDocumentType.CNPJ:
            return cnpj()
        if self is PersonDocumentType.CPF:
            return cpf()
        if self is PersonDocumentType.PAN:
            return pan()
        if self is PersonDocumentType.NATIONAL_ID_CARD:
            return national_id_card()
