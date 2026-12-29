

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .legal_citation_court_document import LegalCitationCourtDocument
from .legal_citation_law import LegalCitationLaw


class LegalCitation(UniversalBaseModel):
    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CountryCode"),
        pydantic.Field(
            alias="CountryCode",
            description="For Courts, the country the court is in. For Statues,? 3 leter country code ISO 3166 alpha2",
        ),
    ] = None
    """
    For Courts, the country the court is in. For Statues,? 3 leter country code ISO 3166 alpha2
    """

    parse_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ParseType"), pydantic.Field(alias="ParseType")
    ] = None
    state: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="State"),
        pydantic.Field(
            alias="State", description="State or province of the court or statue (if applicable) What standard?"
        ),
    ] = None
    """
    State or province of the court or statue (if applicable) What standard?
    """

    type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Type"), pydantic.Field(alias="Type", description="DocType")
    ] = None
    """
    DocType
    """

    courtdocument: typing.Optional[LegalCitationCourtDocument] = None
    law: typing.Optional[LegalCitationLaw] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
