

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .legal_date import LegalDate


class LegalCitationCourtDocumentUnknownDate(UniversalBaseModel):
    """
    Dates that we didn't fully parse, so we don't know exactly what they are, but we are keeping in case it's all we have.
    """

    date: typing_extensions.Annotated[
        typing.Optional[LegalDate], FieldMetadata(alias="Date"), pydantic.Field(alias="Date")
    ] = None
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
