

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TravelRulePiiIvms(UniversalBaseModel):
    full_name: typing_extensions.Annotated[str, FieldMetadata(alias="fullName"), pydantic.Field(alias="fullName")]
    date_of_birth: typing_extensions.Annotated[
        str, FieldMetadata(alias="dateOfBirth"), pydantic.Field(alias="dateOfBirth")
    ]
    place_of_birth: typing_extensions.Annotated[
        str, FieldMetadata(alias="placeOfBirth"), pydantic.Field(alias="placeOfBirth")
    ]
    address: str
    identification_number: typing_extensions.Annotated[
        str, FieldMetadata(alias="identificationNumber"), pydantic.Field(alias="identificationNumber")
    ]
    nationality: str
    country_of_residence: typing_extensions.Annotated[
        str, FieldMetadata(alias="countryOfResidence"), pydantic.Field(alias="countryOfResidence")
    ]
    tax_identification_number: typing_extensions.Annotated[
        str, FieldMetadata(alias="taxIdentificationNumber"), pydantic.Field(alias="taxIdentificationNumber")
    ]
    customer_number: typing_extensions.Annotated[
        str, FieldMetadata(alias="customerNumber"), pydantic.Field(alias="customerNumber")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
