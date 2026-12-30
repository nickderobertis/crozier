

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchQbstTermsOverlapFeatures(UniversalBaseModel):
    """
    QBST terms overlap features for the candidate query.
    """

    qbst_anchor_overlap: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qbstAnchorOverlap"),
        pydantic.Field(
            alias="qbstAnchorOverlap", description="Fraction of salient terms of original query covered by anchor text."
        ),
    ] = None
    """
    Fraction of salient terms of original query covered by anchor text.
    """

    qbst_navboost_overlap: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qbstNavboostOverlap"),
        pydantic.Field(
            alias="qbstNavboostOverlap",
            description="Fraction of salient terms of original query covered by top navboost query of the video.",
        ),
    ] = None
    """
    Fraction of salient terms of original query covered by top navboost query of the video.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
