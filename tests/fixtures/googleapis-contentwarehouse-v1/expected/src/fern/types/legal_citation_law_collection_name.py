

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LegalCitationLawCollectionName(UniversalBaseModel):
    """
    this is used to store information about law collections Normalized is the normalized name for the law (e.g., USC for USCA and USCS) Source is the text that represents the law in the citation
    """

    normalized: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Normalized"), pydantic.Field(alias="Normalized")
    ] = None
    source: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Source"), pydantic.Field(alias="Source")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
