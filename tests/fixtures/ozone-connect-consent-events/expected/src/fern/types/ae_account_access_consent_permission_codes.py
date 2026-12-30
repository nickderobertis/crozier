

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAccountAccessConsentPermissionCodes(enum.StrEnum):
    """
    Specifies the permitted account access policy data types.
    This is a list of the data groups being consented by the User, and requested for authorization with the LFI.
    """

    READ_ACCOUNTS_BASIC = "ReadAccountsBasic"
    READ_ACCOUNTS_DETAIL = "ReadAccountsDetail"
    READ_BALANCES = "ReadBalances"
    READ_BENEFICIARIES_BASIC = "ReadBeneficiariesBasic"
    READ_BENEFICIARIES_DETAIL = "ReadBeneficiariesDetail"
    READ_FX_TRANSACTIONS_BASIC = "ReadFXTransactionsBasic"
    READ_FX_TRANSACTIONS_DETAIL = "ReadFXTransactionsDetail"
    READ_TRANSACTIONS_BASIC = "ReadTransactionsBasic"
    READ_TRANSACTIONS_DETAIL = "ReadTransactionsDetail"
    READ_PRODUCT = "ReadProduct"
    READ_SCHEDULED_PAYMENTS_BASIC = "ReadScheduledPaymentsBasic"
    READ_SCHEDULED_PAYMENTS_DETAIL = "ReadScheduledPaymentsDetail"
    READ_DIRECT_DEBITS = "ReadDirectDebits"
    READ_STANDING_ORDERS_BASIC = "ReadStandingOrdersBasic"
    READ_STANDING_ORDERS_DETAIL = "ReadStandingOrdersDetail"
    READ_CONSENTS = "ReadConsents"
    READ_PARTY_USER = "ReadPartyUser"
    READ_PARTY_USER_IDENTITY = "ReadPartyUserIdentity"
    READ_PARTY = "ReadParty"

    def visit(
        self,
        read_accounts_basic: typing.Callable[[], T_Result],
        read_accounts_detail: typing.Callable[[], T_Result],
        read_balances: typing.Callable[[], T_Result],
        read_beneficiaries_basic: typing.Callable[[], T_Result],
        read_beneficiaries_detail: typing.Callable[[], T_Result],
        read_fx_transactions_basic: typing.Callable[[], T_Result],
        read_fx_transactions_detail: typing.Callable[[], T_Result],
        read_transactions_basic: typing.Callable[[], T_Result],
        read_transactions_detail: typing.Callable[[], T_Result],
        read_product: typing.Callable[[], T_Result],
        read_scheduled_payments_basic: typing.Callable[[], T_Result],
        read_scheduled_payments_detail: typing.Callable[[], T_Result],
        read_direct_debits: typing.Callable[[], T_Result],
        read_standing_orders_basic: typing.Callable[[], T_Result],
        read_standing_orders_detail: typing.Callable[[], T_Result],
        read_consents: typing.Callable[[], T_Result],
        read_party_user: typing.Callable[[], T_Result],
        read_party_user_identity: typing.Callable[[], T_Result],
        read_party: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeAccountAccessConsentPermissionCodes.READ_ACCOUNTS_BASIC:
            return read_accounts_basic()
        if self is AeAccountAccessConsentPermissionCodes.READ_ACCOUNTS_DETAIL:
            return read_accounts_detail()
        if self is AeAccountAccessConsentPermissionCodes.READ_BALANCES:
            return read_balances()
        if self is AeAccountAccessConsentPermissionCodes.READ_BENEFICIARIES_BASIC:
            return read_beneficiaries_basic()
        if self is AeAccountAccessConsentPermissionCodes.READ_BENEFICIARIES_DETAIL:
            return read_beneficiaries_detail()
        if self is AeAccountAccessConsentPermissionCodes.READ_FX_TRANSACTIONS_BASIC:
            return read_fx_transactions_basic()
        if self is AeAccountAccessConsentPermissionCodes.READ_FX_TRANSACTIONS_DETAIL:
            return read_fx_transactions_detail()
        if self is AeAccountAccessConsentPermissionCodes.READ_TRANSACTIONS_BASIC:
            return read_transactions_basic()
        if self is AeAccountAccessConsentPermissionCodes.READ_TRANSACTIONS_DETAIL:
            return read_transactions_detail()
        if self is AeAccountAccessConsentPermissionCodes.READ_PRODUCT:
            return read_product()
        if self is AeAccountAccessConsentPermissionCodes.READ_SCHEDULED_PAYMENTS_BASIC:
            return read_scheduled_payments_basic()
        if self is AeAccountAccessConsentPermissionCodes.READ_SCHEDULED_PAYMENTS_DETAIL:
            return read_scheduled_payments_detail()
        if self is AeAccountAccessConsentPermissionCodes.READ_DIRECT_DEBITS:
            return read_direct_debits()
        if self is AeAccountAccessConsentPermissionCodes.READ_STANDING_ORDERS_BASIC:
            return read_standing_orders_basic()
        if self is AeAccountAccessConsentPermissionCodes.READ_STANDING_ORDERS_DETAIL:
            return read_standing_orders_detail()
        if self is AeAccountAccessConsentPermissionCodes.READ_CONSENTS:
            return read_consents()
        if self is AeAccountAccessConsentPermissionCodes.READ_PARTY_USER:
            return read_party_user()
        if self is AeAccountAccessConsentPermissionCodes.READ_PARTY_USER_IDENTITY:
            return read_party_user_identity()
        if self is AeAccountAccessConsentPermissionCodes.READ_PARTY:
            return read_party()
