

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchVideoAnchorSetRatingScore(UniversalBaseModel):
    """
    Aggregated set level rating score, used in training pipeline, etc.
    """

    average_set_description_quality: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageSetDescriptionQuality"),
        pydantic.Field(
            alias="averageSetDescriptionQuality", description="Average score of set level description quality."
        ),
    ] = None
    """
    Average score of set level description quality.
    """

    average_set_navigation_usefulness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageSetNavigationUsefulness"),
        pydantic.Field(
            alias="averageSetNavigationUsefulness", description="Average score of how useful the set is for navigation."
        ),
    ] = None
    """
    Average score of how useful the set is for navigation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
