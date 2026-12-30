

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .legal_citation_law_collection_name import LegalCitationLawCollectionName
from .legal_citation_law_level import LegalCitationLawLevel
from .legal_date import LegalDate


class LegalCitationLaw(UniversalBaseModel):
    revision_date: typing_extensions.Annotated[
        typing.Optional[LegalDate], FieldMetadata(alias="RevisionDate"), pydantic.Field(alias="RevisionDate")
    ] = None
    status: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Status"), pydantic.Field(alias="Status", description="LawStatus")
    ] = None
    """
    LawStatus
    """

    type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Type"), pydantic.Field(alias="Type", description="LawType")
    ] = None
    """
    LawType
    """

    collectionname: typing.Optional[LegalCitationLawCollectionName] = None
    level: typing.Optional[typing.List[LegalCitationLawLevel]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
