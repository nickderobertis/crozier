

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AwspiiEntityResultName(enum.StrEnum):
    BANK_ACCOUNT_NUMBER = "BANK_ACCOUNT_NUMBER"
    BANK_ROUTING = "BANK_ROUTING"
    CREDIT_DEBIT_NUMBER = "CREDIT_DEBIT_NUMBER"
    CREDIT_DEBIT_CVV = "CREDIT_DEBIT_CVV"
    CREDIT_DEBIT_EXPIRY = "CREDIT_DEBIT_EXPIRY"
    PIN = "PIN"
    EMAIL = "EMAIL"
    ADDRESS = "ADDRESS"
    NAME = "NAME"
    PHONE = "PHONE"
    SSN = "SSN"
    DATE_TIME = "DATE_TIME"
    PASSPORT_NUMBER = "PASSPORT_NUMBER"
    DRIVER_ID = "DRIVER_ID"
    URL = "URL"
    AGE = "AGE"
    USERNAME = "USERNAME"
    PASSWORD = "PASSWORD"
    AWS_ACCESS_KEY = "AWS_ACCESS_KEY"
    AWS_SECRET_KEY = "AWS_SECRET_KEY"
    IP_ADDRESS = "IP_ADDRESS"
    MAC_ADDRESS = "MAC_ADDRESS"
    ALL = "ALL"
    LICENSE_PLATE = "LICENSE_PLATE"
    VEHICLE_IDENTIFICATION_NUMBER = "VEHICLE_IDENTIFICATION_NUMBER"
    UK_NATIONAL_INSURANCE_NUMBER = "UK_NATIONAL_INSURANCE_NUMBER"
    CA_SOCIAL_INSURANCE_NUMBER = "CA_SOCIAL_INSURANCE_NUMBER"
    US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER = "US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER"
    UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER = "UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER"
    IN_PERMANENT_ACCOUNT_NUMBER = "IN_PERMANENT_ACCOUNT_NUMBER"
    IN_NREGA = "IN_NREGA"
    INTERNATIONAL_BANK_ACCOUNT_NUMBER = "INTERNATIONAL_BANK_ACCOUNT_NUMBER"
    SWIFT_CODE = "SWIFT_CODE"
    UK_NATIONAL_HEALTH_SERVICE_NUMBER = "UK_NATIONAL_HEALTH_SERVICE_NUMBER"
    CA_HEALTH_NUMBER = "CA_HEALTH_NUMBER"
    IN_AADHAAR = "IN_AADHAAR"
    IN_VOTER_NUMBER = "IN_VOTER_NUMBER"

    def visit(
        self,
        bank_account_number: typing.Callable[[], T_Result],
        bank_routing: typing.Callable[[], T_Result],
        credit_debit_number: typing.Callable[[], T_Result],
        credit_debit_cvv: typing.Callable[[], T_Result],
        credit_debit_expiry: typing.Callable[[], T_Result],
        pin: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        address: typing.Callable[[], T_Result],
        name: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        ssn: typing.Callable[[], T_Result],
        date_time: typing.Callable[[], T_Result],
        passport_number: typing.Callable[[], T_Result],
        driver_id: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        age: typing.Callable[[], T_Result],
        username: typing.Callable[[], T_Result],
        password: typing.Callable[[], T_Result],
        aws_access_key: typing.Callable[[], T_Result],
        aws_secret_key: typing.Callable[[], T_Result],
        ip_address: typing.Callable[[], T_Result],
        mac_address: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
        license_plate: typing.Callable[[], T_Result],
        vehicle_identification_number: typing.Callable[[], T_Result],
        uk_national_insurance_number: typing.Callable[[], T_Result],
        ca_social_insurance_number: typing.Callable[[], T_Result],
        us_individual_tax_identification_number: typing.Callable[[], T_Result],
        uk_unique_taxpayer_reference_number: typing.Callable[[], T_Result],
        in_permanent_account_number: typing.Callable[[], T_Result],
        in_nrega: typing.Callable[[], T_Result],
        international_bank_account_number: typing.Callable[[], T_Result],
        swift_code: typing.Callable[[], T_Result],
        uk_national_health_service_number: typing.Callable[[], T_Result],
        ca_health_number: typing.Callable[[], T_Result],
        in_aadhaar: typing.Callable[[], T_Result],
        in_voter_number: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AwspiiEntityResultName.BANK_ACCOUNT_NUMBER:
            return bank_account_number()
        if self is AwspiiEntityResultName.BANK_ROUTING:
            return bank_routing()
        if self is AwspiiEntityResultName.CREDIT_DEBIT_NUMBER:
            return credit_debit_number()
        if self is AwspiiEntityResultName.CREDIT_DEBIT_CVV:
            return credit_debit_cvv()
        if self is AwspiiEntityResultName.CREDIT_DEBIT_EXPIRY:
            return credit_debit_expiry()
        if self is AwspiiEntityResultName.PIN:
            return pin()
        if self is AwspiiEntityResultName.EMAIL:
            return email()
        if self is AwspiiEntityResultName.ADDRESS:
            return address()
        if self is AwspiiEntityResultName.NAME:
            return name()
        if self is AwspiiEntityResultName.PHONE:
            return phone()
        if self is AwspiiEntityResultName.SSN:
            return ssn()
        if self is AwspiiEntityResultName.DATE_TIME:
            return date_time()
        if self is AwspiiEntityResultName.PASSPORT_NUMBER:
            return passport_number()
        if self is AwspiiEntityResultName.DRIVER_ID:
            return driver_id()
        if self is AwspiiEntityResultName.URL:
            return url()
        if self is AwspiiEntityResultName.AGE:
            return age()
        if self is AwspiiEntityResultName.USERNAME:
            return username()
        if self is AwspiiEntityResultName.PASSWORD:
            return password()
        if self is AwspiiEntityResultName.AWS_ACCESS_KEY:
            return aws_access_key()
        if self is AwspiiEntityResultName.AWS_SECRET_KEY:
            return aws_secret_key()
        if self is AwspiiEntityResultName.IP_ADDRESS:
            return ip_address()
        if self is AwspiiEntityResultName.MAC_ADDRESS:
            return mac_address()
        if self is AwspiiEntityResultName.ALL:
            return all_()
        if self is AwspiiEntityResultName.LICENSE_PLATE:
            return license_plate()
        if self is AwspiiEntityResultName.VEHICLE_IDENTIFICATION_NUMBER:
            return vehicle_identification_number()
        if self is AwspiiEntityResultName.UK_NATIONAL_INSURANCE_NUMBER:
            return uk_national_insurance_number()
        if self is AwspiiEntityResultName.CA_SOCIAL_INSURANCE_NUMBER:
            return ca_social_insurance_number()
        if self is AwspiiEntityResultName.US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER:
            return us_individual_tax_identification_number()
        if self is AwspiiEntityResultName.UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER:
            return uk_unique_taxpayer_reference_number()
        if self is AwspiiEntityResultName.IN_PERMANENT_ACCOUNT_NUMBER:
            return in_permanent_account_number()
        if self is AwspiiEntityResultName.IN_NREGA:
            return in_nrega()
        if self is AwspiiEntityResultName.INTERNATIONAL_BANK_ACCOUNT_NUMBER:
            return international_bank_account_number()
        if self is AwspiiEntityResultName.SWIFT_CODE:
            return swift_code()
        if self is AwspiiEntityResultName.UK_NATIONAL_HEALTH_SERVICE_NUMBER:
            return uk_national_health_service_number()
        if self is AwspiiEntityResultName.CA_HEALTH_NUMBER:
            return ca_health_number()
        if self is AwspiiEntityResultName.IN_AADHAAR:
            return in_aadhaar()
        if self is AwspiiEntityResultName.IN_VOTER_NUMBER:
            return in_voter_number()
