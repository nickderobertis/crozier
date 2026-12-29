

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_party_identity_residential_address_claim import AePartyIdentityResidentialAddressClaim


class CustomerPersonClaims(UniversalBaseModel):
    """
    Standard Claims:
    [https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims](https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims)
    IdentityAssurance Claims:
    [https://openid.net/specs/openid-connect-4-identity-assurance-1_0.html#name-claims](https://openid.net/specs/openid-connect-4-identity-assurance-1_0.html#name-claims)
    An LFI MUST provide both givenName and familyName for a Retail customer, together with all mandatory properties.
    """

    full_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="fullName"),
        pydantic.Field(
            alias="fullName",
            description="The full name of the account holder, as it appears on the account, as a single string. Used where LFIs hold the account name as a single value.",
        ),
    ]
    """
    The full name of the account holder, as it appears on the account, as a single string. Used where LFIs hold the account name as a single value.
    """

    given_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="givenName"),
        pydantic.Field(
            alias="givenName",
            description="Given name of the Party. Given name (also called forename) is used to differentiate from the surname or family name.",
        ),
    ]
    """
    Given name of the Party. Given name (also called forename) is used to differentiate from the surname or family name.
    """

    family_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="familyName"), pydantic.Field(alias="familyName", description="Surname of the Party")
    ]
    """
    Surname of the Party
    """

    middle_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="middleName"),
        pydantic.Field(alias="middleName", description="Middle name of the Party"),
    ] = None
    """
    Middle name of the Party
    """

    nickname: typing.Optional[str] = pydantic.Field(default=None)
    """
    Nickname of the Party
    """

    emirates_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="emiratesId"),
        pydantic.Field(alias="emiratesId", description="Emirates ID number of the Party"),
    ]
    """
    Emirates ID number of the Party
    """

    emirates_id_expiry_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="emiratesIdExpiryDate"),
        pydantic.Field(alias="emiratesIdExpiryDate", description="Emirates ID card expiry date"),
    ]
    """
    Emirates ID card expiry date
    """

    birth_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="birthDate"),
        pydantic.Field(alias="birthDate", description="Date of birth of the Party"),
    ] = None
    """
    Date of birth of the Party
    """

    source_of_income: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceOfIncome"),
        pydantic.Field(alias="sourceOfIncome", description="The customer source of income"),
    ] = None
    """
    The customer source of income
    """

    salary: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer salary
    """

    nationality: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer nationality, standardised where possible using a recognised three-character code set such as ISO 3166
    """

    residential_address: typing_extensions.Annotated[
        AePartyIdentityResidentialAddressClaim,
        FieldMetadata(alias="residentialAddress"),
        pydantic.Field(alias="residentialAddress"),
    ]
    mobile_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mobileNumber"),
        pydantic.Field(alias="mobileNumber", description="The customer mobile number"),
    ] = None
    """
    The customer mobile number
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer email
    """

    marital_status: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maritalStatus"),
        pydantic.Field(alias="maritalStatus", description="The customer marital status"),
    ] = None
    """
    The customer marital status
    """

    salutation: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer salutation
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The primary language of the customer, standardised where possible using a recognised three-character code set such as ISO 639
    """

    employer_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="employerName"),
        pydantic.Field(alias="employerName", description="The employer name of the customer"),
    ] = None
    """
    The employer name of the customer
    """

    employment_since_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="employmentSinceDate"),
        pydantic.Field(
            alias="employmentSinceDate", description="The date from which the customer was employed by their employer"
        ),
    ] = None
    """
    The date from which the customer was employed by their employer
    """

    powerof_attorney: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="powerofAttorney"),
        pydantic.Field(
            alias="powerofAttorney",
            description="Indicator that labels whether the customer is subject to a power of attorney arrangement",
        ),
    ] = None
    """
    Indicator that labels whether the customer is subject to a power of attorney arrangement
    """

    salary_transfer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="salaryTransfer"),
        pydantic.Field(
            alias="salaryTransfer",
            description="Indicator that labels whether the customer receives their salary in the associated account",
        ),
    ] = None
    """
    Indicator that labels whether the customer receives their salary in the associated account
    """

    profession: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer profession
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="The date at which the customer data was last updated"),
    ] = None
    """
    The date at which the customer data was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
