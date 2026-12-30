

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingLocalRoomConstraint(UniversalBaseModel):
    """
    Constraints for the occupancy of a hotel or vacation rental.
    """

    min_num_bathrooms: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minNumBathrooms"),
        pydantic.Field(alias="minNumBathrooms", description="It is possible to have fractional bathrooms."),
    ] = None
    """
    It is possible to have fractional bathrooms.
    """

    min_num_bedrooms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minNumBedrooms"), pydantic.Field(alias="minNumBedrooms")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
