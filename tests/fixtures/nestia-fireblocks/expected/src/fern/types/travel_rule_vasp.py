

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .travel_rule_issuers import TravelRuleIssuers


class TravelRuleVasp(UniversalBaseModel):
    did: str
    name: str
    verification_status: typing_extensions.Annotated[
        str, FieldMetadata(alias="verificationStatus"), pydantic.Field(alias="verificationStatus")
    ]
    address_line1: typing_extensions.Annotated[
        str, FieldMetadata(alias="addressLine1"), pydantic.Field(alias="addressLine1")
    ]
    address_line2: typing_extensions.Annotated[
        str, FieldMetadata(alias="addressLine2"), pydantic.Field(alias="addressLine2")
    ]
    city: str
    country: str
    email_domains: typing_extensions.Annotated[
        str, FieldMetadata(alias="emailDomains"), pydantic.Field(alias="emailDomains")
    ]
    website: str
    logo: str
    legal_structure: typing_extensions.Annotated[
        str, FieldMetadata(alias="legalStructure"), pydantic.Field(alias="legalStructure")
    ]
    legal_name: typing_extensions.Annotated[str, FieldMetadata(alias="legalName"), pydantic.Field(alias="legalName")]
    year_founded: typing_extensions.Annotated[
        str, FieldMetadata(alias="yearFounded"), pydantic.Field(alias="yearFounded")
    ]
    incorporation_country: typing_extensions.Annotated[
        str, FieldMetadata(alias="incorporationCountry"), pydantic.Field(alias="incorporationCountry")
    ]
    is_regulated: typing_extensions.Annotated[
        str, FieldMetadata(alias="isRegulated"), pydantic.Field(alias="isRegulated")
    ]
    other_names: typing_extensions.Annotated[str, FieldMetadata(alias="otherNames"), pydantic.Field(alias="otherNames")]
    identification_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="identificationType"), pydantic.Field(alias="identificationType")
    ]
    identification_country: typing_extensions.Annotated[
        str, FieldMetadata(alias="identificationCountry"), pydantic.Field(alias="identificationCountry")
    ]
    business_number: typing_extensions.Annotated[
        str, FieldMetadata(alias="businessNumber"), pydantic.Field(alias="businessNumber")
    ]
    regulatory_authorities: typing_extensions.Annotated[
        str, FieldMetadata(alias="regulatoryAuthorities"), pydantic.Field(alias="regulatoryAuthorities")
    ]
    jurisdictions: str
    street: str
    number: str
    unit: str
    post_code: typing_extensions.Annotated[str, FieldMetadata(alias="postCode"), pydantic.Field(alias="postCode")]
    state: str
    certificates: str
    description: str
    travel_rule_openvasp: typing_extensions.Annotated[
        str, FieldMetadata(alias="travelRule_OPENVASP"), pydantic.Field(alias="travelRule_OPENVASP")
    ]
    travel_rule_sygna: typing_extensions.Annotated[
        str, FieldMetadata(alias="travelRule_SYGNA"), pydantic.Field(alias="travelRule_SYGNA")
    ]
    travel_rule_trisa: typing_extensions.Annotated[
        str, FieldMetadata(alias="travelRule_TRISA"), pydantic.Field(alias="travelRule_TRISA")
    ]
    travel_rule_trlight: typing_extensions.Annotated[
        str, FieldMetadata(alias="travelRule_TRLIGHT"), pydantic.Field(alias="travelRule_TRLIGHT")
    ]
    travel_rule_email: typing_extensions.Annotated[
        str, FieldMetadata(alias="travelRule_EMAIL"), pydantic.Field(alias="travelRule_EMAIL")
    ]
    travel_rule_trp: typing_extensions.Annotated[
        str, FieldMetadata(alias="travelRule_TRP"), pydantic.Field(alias="travelRule_TRP")
    ]
    travel_rule_shyft: typing_extensions.Annotated[
        str, FieldMetadata(alias="travelRule_SHYFT"), pydantic.Field(alias="travelRule_SHYFT")
    ]
    travel_rule_ustravelrulewg: typing_extensions.Annotated[
        str, FieldMetadata(alias="travelRule_USTRAVELRULEWG"), pydantic.Field(alias="travelRule_USTRAVELRULEWG")
    ]
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    created_by: typing_extensions.Annotated[str, FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")]
    updated_at: typing_extensions.Annotated[str, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]
    updated_by: typing_extensions.Annotated[str, FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")]
    last_sent_date: typing_extensions.Annotated[
        str, FieldMetadata(alias="lastSentDate"), pydantic.Field(alias="lastSentDate")
    ]
    last_received_date: typing_extensions.Annotated[
        str, FieldMetadata(alias="lastReceivedDate"), pydantic.Field(alias="lastReceivedDate")
    ]
    documents: str
    has_admin: typing_extensions.Annotated[bool, FieldMetadata(alias="hasAdmin"), pydantic.Field(alias="hasAdmin")]
    is_notifiable: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isNotifiable"), pydantic.Field(alias="isNotifiable")
    ]
    issuers: TravelRuleIssuers

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
