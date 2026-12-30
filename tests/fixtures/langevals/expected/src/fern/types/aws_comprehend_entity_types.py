

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AwsComprehendEntityTypes(UniversalBaseModel):
    bank_account_number: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="BANK_ACCOUNT_NUMBER"), pydantic.Field(alias="BANK_ACCOUNT_NUMBER")
    ] = None
    bank_routing: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="BANK_ROUTING"), pydantic.Field(alias="BANK_ROUTING")
    ] = None
    credit_debit_number: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="CREDIT_DEBIT_NUMBER"), pydantic.Field(alias="CREDIT_DEBIT_NUMBER")
    ] = None
    credit_debit_cvv: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="CREDIT_DEBIT_CVV"), pydantic.Field(alias="CREDIT_DEBIT_CVV")
    ] = None
    credit_debit_expiry: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="CREDIT_DEBIT_EXPIRY"), pydantic.Field(alias="CREDIT_DEBIT_EXPIRY")
    ] = None
    pin: typing_extensions.Annotated[typing.Optional[bool], FieldMetadata(alias="PIN"), pydantic.Field(alias="PIN")] = (
        None
    )
    email: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="EMAIL"), pydantic.Field(alias="EMAIL")
    ] = None
    address: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ADDRESS"), pydantic.Field(alias="ADDRESS")
    ] = None
    name: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NAME"), pydantic.Field(alias="NAME")
    ] = None
    phone: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="PHONE"), pydantic.Field(alias="PHONE")
    ] = None
    ssn: typing_extensions.Annotated[typing.Optional[bool], FieldMetadata(alias="SSN"), pydantic.Field(alias="SSN")] = (
        None
    )
    date_time: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="DATE_TIME"), pydantic.Field(alias="DATE_TIME")
    ] = None
    passport_number: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="PASSPORT_NUMBER"), pydantic.Field(alias="PASSPORT_NUMBER")
    ] = None
    driver_id: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="DRIVER_ID"), pydantic.Field(alias="DRIVER_ID")
    ] = None
    url: typing_extensions.Annotated[typing.Optional[bool], FieldMetadata(alias="URL"), pydantic.Field(alias="URL")] = (
        None
    )
    age: typing_extensions.Annotated[typing.Optional[bool], FieldMetadata(alias="AGE"), pydantic.Field(alias="AGE")] = (
        None
    )
    username: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="USERNAME"), pydantic.Field(alias="USERNAME")
    ] = None
    password: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="PASSWORD"), pydantic.Field(alias="PASSWORD")
    ] = None
    aws_access_key: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="AWS_ACCESS_KEY"), pydantic.Field(alias="AWS_ACCESS_KEY")
    ] = None
    aws_secret_key: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="AWS_SECRET_KEY"), pydantic.Field(alias="AWS_SECRET_KEY")
    ] = None
    ip_address: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IP_ADDRESS"), pydantic.Field(alias="IP_ADDRESS")
    ] = None
    mac_address: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="MAC_ADDRESS"), pydantic.Field(alias="MAC_ADDRESS")
    ] = None
    license_plate: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="LICENSE_PLATE"), pydantic.Field(alias="LICENSE_PLATE")
    ] = None
    vehicle_identification_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="VEHICLE_IDENTIFICATION_NUMBER"),
        pydantic.Field(alias="VEHICLE_IDENTIFICATION_NUMBER"),
    ] = None
    uk_national_insurance_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="UK_NATIONAL_INSURANCE_NUMBER"),
        pydantic.Field(alias="UK_NATIONAL_INSURANCE_NUMBER"),
    ] = None
    ca_social_insurance_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="CA_SOCIAL_INSURANCE_NUMBER"),
        pydantic.Field(alias="CA_SOCIAL_INSURANCE_NUMBER"),
    ] = None
    us_individual_tax_identification_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER"),
        pydantic.Field(alias="US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER"),
    ] = None
    uk_unique_taxpayer_reference_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER"),
        pydantic.Field(alias="UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER"),
    ] = None
    in_permanent_account_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IN_PERMANENT_ACCOUNT_NUMBER"),
        pydantic.Field(alias="IN_PERMANENT_ACCOUNT_NUMBER"),
    ] = None
    in_nrega: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IN_NREGA"), pydantic.Field(alias="IN_NREGA")
    ] = None
    international_bank_account_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="INTERNATIONAL_BANK_ACCOUNT_NUMBER"),
        pydantic.Field(alias="INTERNATIONAL_BANK_ACCOUNT_NUMBER"),
    ] = None
    swift_code: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="SWIFT_CODE"), pydantic.Field(alias="SWIFT_CODE")
    ] = None
    uk_national_health_service_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="UK_NATIONAL_HEALTH_SERVICE_NUMBER"),
        pydantic.Field(alias="UK_NATIONAL_HEALTH_SERVICE_NUMBER"),
    ] = None
    ca_health_number: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="CA_HEALTH_NUMBER"), pydantic.Field(alias="CA_HEALTH_NUMBER")
    ] = None
    in_aadhaar: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IN_AADHAAR"), pydantic.Field(alias="IN_AADHAAR")
    ] = None
    in_voter_number: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IN_VOTER_NUMBER"), pydantic.Field(alias="IN_VOTER_NUMBER")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
