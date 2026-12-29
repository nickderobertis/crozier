

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssetOcrResponseDto(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[str, FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId")]
    box_score: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="boxScore"),
        pydantic.Field(alias="boxScore", description="Confidence score for text detection box"),
    ]
    """
    Confidence score for text detection box
    """

    id: str
    text: str = pydantic.Field()
    """
    Recognized text
    """

    text_score: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="textScore"),
        pydantic.Field(alias="textScore", description="Confidence score for text recognition"),
    ]
    """
    Confidence score for text recognition
    """

    x1: float = pydantic.Field()
    """
    Normalized x coordinate of box corner 1 (0-1)
    """

    x2: float = pydantic.Field()
    """
    Normalized x coordinate of box corner 2 (0-1)
    """

    x3: float = pydantic.Field()
    """
    Normalized x coordinate of box corner 3 (0-1)
    """

    x4: float = pydantic.Field()
    """
    Normalized x coordinate of box corner 4 (0-1)
    """

    y1: float = pydantic.Field()
    """
    Normalized y coordinate of box corner 1 (0-1)
    """

    y2: float = pydantic.Field()
    """
    Normalized y coordinate of box corner 2 (0-1)
    """

    y3: float = pydantic.Field()
    """
    Normalized y coordinate of box corner 3 (0-1)
    """

    y4: float = pydantic.Field()
    """
    Normalized y coordinate of box corner 4 (0-1)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
