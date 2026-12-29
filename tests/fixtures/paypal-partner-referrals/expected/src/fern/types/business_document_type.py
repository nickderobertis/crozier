

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BusinessDocumentType(enum.StrEnum):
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
    BUSINESS_REGISTRATION = "BUSINESS_REGISTRATION"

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
        business_registration: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BusinessDocumentType.SOCIAL_SECURITY_NUMBER:
            return social_security_number()
        if self is BusinessDocumentType.EMPLOYMENT_IDENTIFICATION_NUMBER:
            return employment_identification_number()
        if self is BusinessDocumentType.TAX_IDENTIFICATION_NUMBER:
            return tax_identification_number()
        if self is BusinessDocumentType.PASSPORT_NUMBER:
            return passport_number()
        if self is BusinessDocumentType.PENSION_FUND_ID:
            return pension_fund_id()
        if self is BusinessDocumentType.MEDICAL_INSURANCE_ID:
            return medical_insurance_id()
        if self is BusinessDocumentType.CNPJ:
            return cnpj()
        if self is BusinessDocumentType.CPF:
            return cpf()
        if self is BusinessDocumentType.PAN:
            return pan()
        if self is BusinessDocumentType.BUSINESS_REGISTRATION:
            return business_registration()
