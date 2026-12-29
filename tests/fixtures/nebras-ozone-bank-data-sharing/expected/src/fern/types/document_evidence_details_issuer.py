

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_postal_address import AePostalAddress
from .document_evidence_details_issuer_country_code import DocumentEvidenceDetailsIssuerCountryCode


class DocumentEvidenceDetailsIssuer(UniversalBaseModel):
    """
    Containing information about the issuer of this document.
    """

    name: str = pydantic.Field()
    """
    Designation of the issuer of the document.
    """

    address: AePostalAddress
    country_code: typing_extensions.Annotated[
        DocumentEvidenceDetailsIssuerCountryCode,
        FieldMetadata(alias="countryCode"),
        pydantic.Field(
            alias="countryCode",
            description="String containing the name of the region(s)/state(s)/province(s)/municipality(ies) that issuer has jurisdiction over (if this information is not common knowledge or derivable from the address)",
        ),
    ]
    """
    String containing the name of the region(s)/state(s)/province(s)/municipality(ies) that issuer has jurisdiction over (if this information is not common knowledge or derivable from the address)
    """

    jurisdiction: str = pydantic.Field()
    """
    String containing the name of the region(s)/state(s)/province(s)/municipality(ies) that issuer has jurisdiction over (if this information is not common knowledge or derivable from the address)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
