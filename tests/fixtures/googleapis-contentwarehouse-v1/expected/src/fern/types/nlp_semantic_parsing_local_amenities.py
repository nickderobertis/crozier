

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_semantic_parsing_local_amenities_type_item import NlpSemanticParsingLocalAmenitiesTypeItem


class NlpSemanticParsingLocalAmenities(UniversalBaseModel):
    """
    A list of amenity constraints. There is an implicit AND relationship between the different constraints.
    """

    type: typing.Optional[typing.List[NlpSemanticParsingLocalAmenitiesTypeItem]] = pydantic.Field(default=None)
    """
    Applied amenity constraints. Nothing should be inferred about the ordering of the values in this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
