

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_postal_address import AePostalAddress


class CustomerCorporateClaims(UniversalBaseModel):
    """
    Standard claims for corporate or SME entities.
    """

    business_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="businessName"),
        pydantic.Field(alias="businessName", description="The name of the business."),
    ]
    """
    The name of the business.
    """

    trade_licence_number: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="tradeLicenceNumber"),
        pydantic.Field(alias="tradeLicenceNumber", description="Trade License Number of the business."),
    ]
    """
    Trade License Number of the business.
    """

    tax_identification_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="taxIdentificationNumber"),
        pydantic.Field(
            alias="taxIdentificationNumber", description="The tax identification number or VAT number for the company."
        ),
    ] = None
    """
    The tax identification number or VAT number for the company.
    """

    date_of_incorporation: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="dateOfIncorporation"),
        pydantic.Field(alias="dateOfIncorporation", description="The date the company was legally incorporated."),
    ] = None
    """
    The date the company was legally incorporated.
    """

    country_of_incorporation: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryOfIncorporation"),
        pydantic.Field(alias="countryOfIncorporation", description="The country where the company is incorporated."),
    ] = None
    """
    The country where the company is incorporated.
    """

    corporate_address: typing_extensions.Annotated[
        typing.Optional[AePostalAddress],
        FieldMetadata(alias="corporateAddress"),
        pydantic.Field(alias="corporateAddress"),
    ] = None
    corporate_contact_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="corporateContactEmail"),
        pydantic.Field(
            alias="corporateContactEmail", description="The primary email address for corporate communications."
        ),
    ] = None
    """
    The primary email address for corporate communications.
    """

    corporate_contact_phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="corporateContactPhoneNumber"),
        pydantic.Field(
            alias="corporateContactPhoneNumber", description="The primary phone number for corporate communications."
        ),
    ] = None
    """
    The primary phone number for corporate communications.
    """

    industry: typing.Optional[str] = pydantic.Field(default=None)
    """
    The industry or sector in which the company operates.
    """

    company_website: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="companyWebsite"),
        pydantic.Field(alias="companyWebsite", description="The official website of the company."),
    ] = None
    """
    The official website of the company.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
