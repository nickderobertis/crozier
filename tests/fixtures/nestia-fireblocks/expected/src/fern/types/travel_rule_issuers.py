

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .travel_rule_issuer import TravelRuleIssuer


class TravelRuleIssuers(UniversalBaseModel):
    year_founded: typing_extensions.Annotated[
        TravelRuleIssuer, FieldMetadata(alias="yearFounded"), pydantic.Field(alias="yearFounded")
    ]
    is_regulated: typing_extensions.Annotated[
        TravelRuleIssuer, FieldMetadata(alias="isRegulated"), pydantic.Field(alias="isRegulated")
    ]
    regulatory_authorities: typing_extensions.Annotated[
        TravelRuleIssuer, FieldMetadata(alias="regulatoryAuthorities"), pydantic.Field(alias="regulatoryAuthorities")
    ]
    name: TravelRuleIssuer
    logo: TravelRuleIssuer
    website: TravelRuleIssuer
    legal_name: typing_extensions.Annotated[
        TravelRuleIssuer, FieldMetadata(alias="legalName"), pydantic.Field(alias="legalName")
    ]
    legal_structure: typing_extensions.Annotated[
        TravelRuleIssuer, FieldMetadata(alias="legalStructure"), pydantic.Field(alias="legalStructure")
    ]
    incorporation_country: typing_extensions.Annotated[
        TravelRuleIssuer, FieldMetadata(alias="incorporationCountry"), pydantic.Field(alias="incorporationCountry")
    ]
    business_number: typing_extensions.Annotated[
        TravelRuleIssuer, FieldMetadata(alias="businessNumber"), pydantic.Field(alias="businessNumber")
    ]
    address_line1: typing_extensions.Annotated[
        TravelRuleIssuer, FieldMetadata(alias="addressLine1"), pydantic.Field(alias="addressLine1")
    ]
    city: TravelRuleIssuer
    country: TravelRuleIssuer
    description: TravelRuleIssuer

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
