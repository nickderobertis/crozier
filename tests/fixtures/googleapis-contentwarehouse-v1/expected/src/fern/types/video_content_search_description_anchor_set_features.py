

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchDescriptionAnchorSetFeatures(UniversalBaseModel):
    asr_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="asrAnchorCount"),
        pydantic.Field(
            alias="asrAnchorCount",
            description="The number of description anchors that were matched to captions in the ASR.",
        ),
    ] = None
    """
    The number of description anchors that were matched to captions in the ASR.
    """

    asr_anchor_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="asrAnchorFraction"),
        pydantic.Field(
            alias="asrAnchorFraction", description="The fraction of anchors that were matched to captions in the ASR."
        ),
    ] = None
    """
    The fraction of anchors that were matched to captions in the ASR.
    """

    unique_asr_mid_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="uniqueAsrMidCount"),
        pydantic.Field(
            alias="uniqueAsrMidCount",
            description="The number of unique mids which where matched to description anchors.",
        ),
    ] = None
    """
    The number of unique mids which where matched to description anchors.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
