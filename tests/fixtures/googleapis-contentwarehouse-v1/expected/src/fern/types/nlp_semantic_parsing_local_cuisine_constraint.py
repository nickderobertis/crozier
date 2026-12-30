

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingLocalCuisineConstraint(UniversalBaseModel):
    """
    Constraint for cuisine type, such as "chinese", "italian", "thai", "burgers", etc.
    """

    cuisine_gcid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cuisineGcid"), pydantic.Field(alias="cuisineGcid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
