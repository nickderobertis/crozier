

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sdr_embedding import SdrEmbedding
from .sdr_scroll_to import SdrScrollTo


class SdrPageAnchorsSitelink(UniversalBaseModel):
    embedding: typing.Optional[SdrEmbedding] = pydantic.Field(default=None)
    """
    Needed for relevance scoring.
    """

    geometry_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="geometryScore"),
        pydantic.Field(alias="geometryScore", description="aggregate score from Section Geometry."),
    ] = None
    """
    aggregate score from Section Geometry.
    """

    heading_abbrv_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="headingAbbrvScore"),
        pydantic.Field(alias="headingAbbrvScore", description="Heading Abbreviation score."),
    ] = None
    """
    Heading Abbreviation score.
    """

    hp_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="hpScore"),
        pydantic.Field(alias="hpScore", description="Needed for heading/passage filtering."),
    ] = None
    """
    Needed for heading/passage filtering.
    """

    level: typing.Optional[int] = None
    scroll_to: typing_extensions.Annotated[
        typing.Optional[SdrScrollTo], FieldMetadata(alias="scrollTo"), pydantic.Field(alias="scrollTo")
    ] = None
    section_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sectionHeight"),
        pydantic.Field(
            alias="sectionHeight", description="Needed for Geometry Scoring and backoffs. from Section Geometry."
        ),
    ] = None
    """
    Needed for Geometry Scoring and backoffs. from Section Geometry.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Heading/Reformulated text is needed to display.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
