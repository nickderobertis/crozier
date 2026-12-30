

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeInsuranceConsentPermissionCodes(enum.StrEnum):
    READ_INSURANCE_POLICIES = "ReadInsurancePolicies"
    READ_CUSTOMER_BASIC = "ReadCustomerBasic"
    READ_CUSTOMER_DETAIL = "ReadCustomerDetail"
    READ_CUSTOMER_PAYMENT_DETAILS = "ReadCustomerPaymentDetails"
    READ_INSURANCE_PRODUCT = "ReadInsuranceProduct"
    READ_CUSTOMER_CLAIMS = "ReadCustomerClaims"
    READ_INSURANCE_PREMIUM = "ReadInsurancePremium"

    def visit(
        self,
        read_insurance_policies: typing.Callable[[], T_Result],
        read_customer_basic: typing.Callable[[], T_Result],
        read_customer_detail: typing.Callable[[], T_Result],
        read_customer_payment_details: typing.Callable[[], T_Result],
        read_insurance_product: typing.Callable[[], T_Result],
        read_customer_claims: typing.Callable[[], T_Result],
        read_insurance_premium: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeInsuranceConsentPermissionCodes.READ_INSURANCE_POLICIES:
            return read_insurance_policies()
        if self is AeInsuranceConsentPermissionCodes.READ_CUSTOMER_BASIC:
            return read_customer_basic()
        if self is AeInsuranceConsentPermissionCodes.READ_CUSTOMER_DETAIL:
            return read_customer_detail()
        if self is AeInsuranceConsentPermissionCodes.READ_CUSTOMER_PAYMENT_DETAILS:
            return read_customer_payment_details()
        if self is AeInsuranceConsentPermissionCodes.READ_INSURANCE_PRODUCT:
            return read_insurance_product()
        if self is AeInsuranceConsentPermissionCodes.READ_CUSTOMER_CLAIMS:
            return read_customer_claims()
        if self is AeInsuranceConsentPermissionCodes.READ_INSURANCE_PREMIUM:
            return read_insurance_premium()
