

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConceptsConceptId(UniversalBaseModel):
    concept_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="conceptId"), pydantic.Field(alias="conceptId")
    ] = None
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    uint64 bring lots of issues, and string a better practice.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
