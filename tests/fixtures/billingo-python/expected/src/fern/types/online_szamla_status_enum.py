

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OnlineSzamlaStatusEnum(enum.StrEnum):
    ABORTED = "aborted"
    DONE = "done"
    EMPTY_ORGANIZATION_COUNTRY_CODE = "empty_organization_country_code"
    EMPTY_PARTNER_COUNTRY_CODE = "empty_partner_country_code"
    EMPTY_TAX = "empty_tax"
    FORBIDDEN = "forbidden"
    INVALID_ADDRESS = "invalid_address"
    INVALID_CLIENT = "invalid_client"
    INVALID_CONVERSION_RATE = "invalid_conversion_rate"
    INVALID_CUSTOMER = "invalid_customer"
    INVALID_INVOICE_REFERENCE = "invalid_invoice_reference"
    INVALID_POSTALCODE = "invalid_postalcode"
    INVALID_SECURITY_USER = "invalid_security_user"
    INVALID_TAX = "invalid_tax"
    INVALID_TAX_NUMBER = "invalid_tax_number"
    INVALID_USER_RELATION = "invalid_user_relation"
    INVALID_VAT_DATA = "invalid_vat_data"
    INVOICE_NUMBER_NOT_UNIQUE = "invoice_number_not_unique"
    KOBAK_PROCESSING = "kobak_processing"
    MISSING_DOCUMENT_ITEM_NAME = "missing_document_item_name"
    NAV_WARN = "nav_warn"
    NO_ONLINE_SZAMLA_SETTINGS = "no_online_szamla_settings"
    NO_SEND_BY_USER = "no_send_by_user"
    NON_EXIST_TAX_NUMBER = "non_exist_tax_number"
    NOT_UNIQUE = "not unique"
    NOT_CHECKED = "not_checked"
    NOT_REGISTERED_CUSTOMER = "not_registered_customer"
    PROCESSING = "processing"
    RECEIVED = "received"
    SAVED = "saved"
    SEND_FAILED = "send_failed"
    SENT = "sent"
    STARTED = "started"
    TECHNICAL_ERROR = "technical_error"
    UNDER_TAX_LIMIT = "under_tax_limit"
    USER_HAS_INVALID_KOBAK = "user_has_invalid_kobak"
    USER_HASNOT_KOBAK = "user_hasnot_kobak"
    VALIDATION_OK = "validation_ok"

    def visit(
        self,
        aborted: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        empty_organization_country_code: typing.Callable[[], T_Result],
        empty_partner_country_code: typing.Callable[[], T_Result],
        empty_tax: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
        invalid_address: typing.Callable[[], T_Result],
        invalid_client: typing.Callable[[], T_Result],
        invalid_conversion_rate: typing.Callable[[], T_Result],
        invalid_customer: typing.Callable[[], T_Result],
        invalid_invoice_reference: typing.Callable[[], T_Result],
        invalid_postalcode: typing.Callable[[], T_Result],
        invalid_security_user: typing.Callable[[], T_Result],
        invalid_tax: typing.Callable[[], T_Result],
        invalid_tax_number: typing.Callable[[], T_Result],
        invalid_user_relation: typing.Callable[[], T_Result],
        invalid_vat_data: typing.Callable[[], T_Result],
        invoice_number_not_unique: typing.Callable[[], T_Result],
        kobak_processing: typing.Callable[[], T_Result],
        missing_document_item_name: typing.Callable[[], T_Result],
        nav_warn: typing.Callable[[], T_Result],
        no_online_szamla_settings: typing.Callable[[], T_Result],
        no_send_by_user: typing.Callable[[], T_Result],
        non_exist_tax_number: typing.Callable[[], T_Result],
        not_unique: typing.Callable[[], T_Result],
        not_checked: typing.Callable[[], T_Result],
        not_registered_customer: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        received: typing.Callable[[], T_Result],
        saved: typing.Callable[[], T_Result],
        send_failed: typing.Callable[[], T_Result],
        sent: typing.Callable[[], T_Result],
        started: typing.Callable[[], T_Result],
        technical_error: typing.Callable[[], T_Result],
        under_tax_limit: typing.Callable[[], T_Result],
        user_has_invalid_kobak: typing.Callable[[], T_Result],
        user_hasnot_kobak: typing.Callable[[], T_Result],
        validation_ok: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OnlineSzamlaStatusEnum.ABORTED:
            return aborted()
        if self is OnlineSzamlaStatusEnum.DONE:
            return done()
        if self is OnlineSzamlaStatusEnum.EMPTY_ORGANIZATION_COUNTRY_CODE:
            return empty_organization_country_code()
        if self is OnlineSzamlaStatusEnum.EMPTY_PARTNER_COUNTRY_CODE:
            return empty_partner_country_code()
        if self is OnlineSzamlaStatusEnum.EMPTY_TAX:
            return empty_tax()
        if self is OnlineSzamlaStatusEnum.FORBIDDEN:
            return forbidden()
        if self is OnlineSzamlaStatusEnum.INVALID_ADDRESS:
            return invalid_address()
        if self is OnlineSzamlaStatusEnum.INVALID_CLIENT:
            return invalid_client()
        if self is OnlineSzamlaStatusEnum.INVALID_CONVERSION_RATE:
            return invalid_conversion_rate()
        if self is OnlineSzamlaStatusEnum.INVALID_CUSTOMER:
            return invalid_customer()
        if self is OnlineSzamlaStatusEnum.INVALID_INVOICE_REFERENCE:
            return invalid_invoice_reference()
        if self is OnlineSzamlaStatusEnum.INVALID_POSTALCODE:
            return invalid_postalcode()
        if self is OnlineSzamlaStatusEnum.INVALID_SECURITY_USER:
            return invalid_security_user()
        if self is OnlineSzamlaStatusEnum.INVALID_TAX:
            return invalid_tax()
        if self is OnlineSzamlaStatusEnum.INVALID_TAX_NUMBER:
            return invalid_tax_number()
        if self is OnlineSzamlaStatusEnum.INVALID_USER_RELATION:
            return invalid_user_relation()
        if self is OnlineSzamlaStatusEnum.INVALID_VAT_DATA:
            return invalid_vat_data()
        if self is OnlineSzamlaStatusEnum.INVOICE_NUMBER_NOT_UNIQUE:
            return invoice_number_not_unique()
        if self is OnlineSzamlaStatusEnum.KOBAK_PROCESSING:
            return kobak_processing()
        if self is OnlineSzamlaStatusEnum.MISSING_DOCUMENT_ITEM_NAME:
            return missing_document_item_name()
        if self is OnlineSzamlaStatusEnum.NAV_WARN:
            return nav_warn()
        if self is OnlineSzamlaStatusEnum.NO_ONLINE_SZAMLA_SETTINGS:
            return no_online_szamla_settings()
        if self is OnlineSzamlaStatusEnum.NO_SEND_BY_USER:
            return no_send_by_user()
        if self is OnlineSzamlaStatusEnum.NON_EXIST_TAX_NUMBER:
            return non_exist_tax_number()
        if self is OnlineSzamlaStatusEnum.NOT_UNIQUE:
            return not_unique()
        if self is OnlineSzamlaStatusEnum.NOT_CHECKED:
            return not_checked()
        if self is OnlineSzamlaStatusEnum.NOT_REGISTERED_CUSTOMER:
            return not_registered_customer()
        if self is OnlineSzamlaStatusEnum.PROCESSING:
            return processing()
        if self is OnlineSzamlaStatusEnum.RECEIVED:
            return received()
        if self is OnlineSzamlaStatusEnum.SAVED:
            return saved()
        if self is OnlineSzamlaStatusEnum.SEND_FAILED:
            return send_failed()
        if self is OnlineSzamlaStatusEnum.SENT:
            return sent()
        if self is OnlineSzamlaStatusEnum.STARTED:
            return started()
        if self is OnlineSzamlaStatusEnum.TECHNICAL_ERROR:
            return technical_error()
        if self is OnlineSzamlaStatusEnum.UNDER_TAX_LIMIT:
            return under_tax_limit()
        if self is OnlineSzamlaStatusEnum.USER_HAS_INVALID_KOBAK:
            return user_has_invalid_kobak()
        if self is OnlineSzamlaStatusEnum.USER_HASNOT_KOBAK:
            return user_hasnot_kobak()
        if self is OnlineSzamlaStatusEnum.VALIDATION_OK:
            return validation_ok()
