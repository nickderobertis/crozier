

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncAssetOcrV1(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId", description="Asset ID")
    ]
    """
    Asset ID
    """

    box_score: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="boxScore"),
        pydantic.Field(alias="boxScore", description="Confidence score of the bounding box"),
    ]
    """
    Confidence score of the bounding box
    """

    id: str = pydantic.Field()
    """
    OCR entry ID
    """

    is_visible: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isVisible"),
        pydantic.Field(alias="isVisible", description="Whether the OCR entry is visible"),
    ]
    """
    Whether the OCR entry is visible
    """

    text: str = pydantic.Field()
    """
    Recognized text content
    """

    text_score: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="textScore"),
        pydantic.Field(alias="textScore", description="Confidence score of the recognized text"),
    ]
    """
    Confidence score of the recognized text
    """

    x1: float = pydantic.Field()
    """
    Top-left X coordinate (normalized 0–1)
    """

    x2: float = pydantic.Field()
    """
    Top-right X coordinate (normalized 0–1)
    """

    x3: float = pydantic.Field()
    """
    Bottom-right X coordinate (normalized 0–1)
    """

    x4: float = pydantic.Field()
    """
    Bottom-left X coordinate (normalized 0–1)
    """

    y1: float = pydantic.Field()
    """
    Top-left Y coordinate (normalized 0–1)
    """

    y2: float = pydantic.Field()
    """
    Top-right Y coordinate (normalized 0–1)
    """

    y3: float = pydantic.Field()
    """
    Bottom-right Y coordinate (normalized 0–1)
    """

    y4: float = pydantic.Field()
    """
    Bottom-left Y coordinate (normalized 0–1)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
