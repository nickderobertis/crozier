

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchVideoAnchorRatingScore(UniversalBaseModel):
    """
    Aggregated rating score, used in training pipeline, etc.
    """

    average_bookmark_usefulness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageBookmarkUsefulness"),
        pydantic.Field(alias="averageBookmarkUsefulness", description="Average score of bookmark usefulness."),
    ] = None
    """
    Average score of bookmark usefulness.
    """

    average_description_quality: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageDescriptionQuality"),
        pydantic.Field(alias="averageDescriptionQuality", description="Average score of description quality."),
    ] = None
    """
    Average score of description quality.
    """

    furball_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="furballUrl"),
        pydantic.Field(
            alias="furballUrl", description="Furball URL(s) of the rating score (may have been rated more than once)"
        ),
    ] = None
    """
    Furball URL(s) of the rating score (may have been rated more than once)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
