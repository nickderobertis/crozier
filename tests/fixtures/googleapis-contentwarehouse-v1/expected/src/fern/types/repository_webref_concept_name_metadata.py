

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefConceptNameMetadata(UniversalBaseModel):
    """
    Metadata proto to be stored in concept tables. Note: Name table only stores name_type_mask for better performance. Remember to change NameToConceptEntry if you add a field to this proto. Note: in the annotator output only URL and PHONE_NUMBER are populated.
    """

    name_type_mask: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nameTypeMask"),
        pydantic.Field(alias="nameTypeMask", description="Bitfield of ConceptNameMetadata::NameType bits."),
    ] = None
    """
    Bitfield of ConceptNameMetadata::NameType bits.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
