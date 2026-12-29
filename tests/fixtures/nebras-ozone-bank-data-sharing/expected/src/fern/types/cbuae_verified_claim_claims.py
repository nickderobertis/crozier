

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_party_identity_residential_address_claim import AePartyIdentityResidentialAddressClaim
from .ae_postal_address import AePostalAddress


class CbuaeVerifiedClaimClaims_Person(UniversalBaseModel):
    """
    Claims related to a person or a business.
    * When `customerCategory` is provided in the response and the value is set to `Retail` then `identityType`
      must be set to  `Person`.

    * When `customerCategory` is provided in the response and the value is set to `SME` or `Corporate` then
      `identityType` must be set to `Business`.
    """

    identity_type: typing_extensions.Annotated[
        typing.Literal["Person"], FieldMetadata(alias="identityType"), pydantic.Field(alias="identityType")
    ] = "Person"
    full_name: typing_extensions.Annotated[str, FieldMetadata(alias="fullName"), pydantic.Field(alias="fullName")]
    given_name: typing_extensions.Annotated[str, FieldMetadata(alias="givenName"), pydantic.Field(alias="givenName")]
    family_name: typing_extensions.Annotated[str, FieldMetadata(alias="familyName"), pydantic.Field(alias="familyName")]
    middle_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="middleName"), pydantic.Field(alias="middleName")
    ] = None
    nickname: typing.Optional[str] = None
    emirates_id: typing_extensions.Annotated[str, FieldMetadata(alias="emiratesId"), pydantic.Field(alias="emiratesId")]
    emirates_id_expiry_date: typing_extensions.Annotated[
        dt.date, FieldMetadata(alias="emiratesIdExpiryDate"), pydantic.Field(alias="emiratesIdExpiryDate")
    ]
    birth_date: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="birthDate"), pydantic.Field(alias="birthDate")
    ] = None
    source_of_income: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceOfIncome"), pydantic.Field(alias="sourceOfIncome")
    ] = None
    salary: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    residential_address: typing_extensions.Annotated[
        AePartyIdentityResidentialAddressClaim,
        FieldMetadata(alias="residentialAddress"),
        pydantic.Field(alias="residentialAddress"),
    ]
    mobile_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mobileNumber"), pydantic.Field(alias="mobileNumber")
    ] = None
    email: typing.Optional[str] = None
    marital_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="maritalStatus"), pydantic.Field(alias="maritalStatus")
    ] = None
    salutation: typing.Optional[str] = None
    language: typing.Optional[str] = None
    employer_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="employerName"), pydantic.Field(alias="employerName")
    ] = None
    employment_since_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="employmentSinceDate"),
        pydantic.Field(alias="employmentSinceDate"),
    ] = None
    powerof_attorney: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="powerofAttorney"), pydantic.Field(alias="powerofAttorney")
    ] = None
    salary_transfer: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="salaryTransfer"), pydantic.Field(alias="salaryTransfer")
    ] = None
    profession: typing.Optional[str] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CbuaeVerifiedClaimClaims_Business(UniversalBaseModel):
    """
    Claims related to a person or a business.
    * When `customerCategory` is provided in the response and the value is set to `Retail` then `identityType`
      must be set to  `Person`.

    * When `customerCategory` is provided in the response and the value is set to `SME` or `Corporate` then
      `identityType` must be set to `Business`.
    """

    identity_type: typing_extensions.Annotated[
        typing.Literal["Business"], FieldMetadata(alias="identityType"), pydantic.Field(alias="identityType")
    ] = "Business"
    business_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="businessName"), pydantic.Field(alias="businessName")
    ]
    trade_licence_number: typing_extensions.Annotated[
        str, FieldMetadata(alias="tradeLicenceNumber"), pydantic.Field(alias="tradeLicenceNumber")
    ]
    tax_identification_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="taxIdentificationNumber"),
        pydantic.Field(alias="taxIdentificationNumber"),
    ] = None
    date_of_incorporation: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="dateOfIncorporation"),
        pydantic.Field(alias="dateOfIncorporation"),
    ] = None
    country_of_incorporation: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryOfIncorporation"),
        pydantic.Field(alias="countryOfIncorporation"),
    ] = None
    corporate_address: typing_extensions.Annotated[
        typing.Optional[AePostalAddress],
        FieldMetadata(alias="corporateAddress"),
        pydantic.Field(alias="corporateAddress"),
    ] = None
    corporate_contact_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="corporateContactEmail"),
        pydantic.Field(alias="corporateContactEmail"),
    ] = None
    corporate_contact_phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="corporateContactPhoneNumber"),
        pydantic.Field(alias="corporateContactPhoneNumber"),
    ] = None
    industry: typing.Optional[str] = None
    company_website: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="companyWebsite"), pydantic.Field(alias="companyWebsite")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CbuaeVerifiedClaimClaims = typing_extensions.Annotated[
    typing.Union[CbuaeVerifiedClaimClaims_Person, CbuaeVerifiedClaimClaims_Business],
    pydantic.Field(discriminator="identity_type"),
]
