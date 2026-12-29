

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DocumentEvidenceDetailsIssuerCountryCode(UniversalBaseModel):
    """
    String containing the name of the region(s)/state(s)/province(s)/municipality(ies) that issuer has jurisdiction over (if this information is not common knowledge or derivable from the address)
    """

    country_code: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="CountryCode"),
        pydantic.Field(
            alias="CountryCode", description="Nation with its own government, occupying a particular territory."
        ),
    ]
    """
    Nation with its own government, occupying a particular territory.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
