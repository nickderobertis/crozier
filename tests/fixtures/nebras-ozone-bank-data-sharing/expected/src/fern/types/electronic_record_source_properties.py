

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_postal_address import AePostalAddress
from .electronic_record_source_properties_country_code import ElectronicRecordSourcePropertiesCountryCode


class ElectronicRecordSourceProperties(UniversalBaseModel):
    """
    Information about the source of this record
    """

    name: str = pydantic.Field()
    """
    Designation of the source of the electronic_record
    """

    address: AePostalAddress
    country_code: typing_extensions.Annotated[
        ElectronicRecordSourcePropertiesCountryCode,
        FieldMetadata(alias="countryCode"),
        pydantic.Field(
            alias="countryCode",
            description="String containing the name of the region(s) / state(s) / province(s) / municipality(ies) that source has jurisdiction over (if it's not common knowledge or derivable from the address)",
        ),
    ]
    """
    String containing the name of the region(s) / state(s) / province(s) / municipality(ies) that source has jurisdiction over (if it's not common knowledge or derivable from the address)
    """

    jurisdiction: str = pydantic.Field()
    """
    String containing the name of the region(s) / state(s) / province(s) / municipality(ies) that source has jurisdiction over (if it's not common knowledge or derivable from the address)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
