

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .legal_citation_court_document_court_name_component import LegalCitationCourtDocumentCourtNameComponent


class LegalCitationCourtDocumentCourt(UniversalBaseModel):
    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DisplayName"),
        pydantic.Field(alias="DisplayName", description="The name of the court to be displayed to users."),
    ] = None
    """
    The name of the court to be displayed to users.
    """

    level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Level"),
        pydantic.Field(
            alias="Level",
            description="Maybe be redundant with the Name. We can remove this later if we don't find it useful. Court Level",
        ),
    ] = None
    """
    Maybe be redundant with the Name. We can remove this later if we don't find it useful. Court Level
    """

    name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Name"),
        pydantic.Field(alias="Name", description='Court id for matching records; "name" is a historic misnomer.'),
    ] = None
    """
    Court id for matching records; "name" is a historic misnomer.
    """

    original_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OriginalName"),
        pydantic.Field(
            alias="OriginalName", description="The name of the court as taken directly from the source document"
        ),
    ] = None
    """
    The name of the court as taken directly from the source document
    """

    namecomponent: typing.Optional[typing.List[LegalCitationCourtDocumentCourtNameComponent]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
