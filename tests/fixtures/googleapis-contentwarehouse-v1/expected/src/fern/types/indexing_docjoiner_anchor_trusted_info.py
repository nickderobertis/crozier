

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingDocjoinerAnchorTrustedInfo(UniversalBaseModel):
    """
    This message summarized anchors of one trusted site.
    """

    matched_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="matchedScore"),
        pydantic.Field(
            alias="matchedScore",
            description="Difference in KL-divergence from spam and non-spam anchors. Value >0 indicate that anchor text from this trusted source is similar to anchors classified as spam which means that spammy anchors are legitimate.",
        ),
    ] = None
    """
    Difference in KL-divergence from spam and non-spam anchors. Value >0 indicate that anchor text from this trusted source is similar to anchors classified as spam which means that spammy anchors are legitimate.
    """

    matched_score_info: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="matchedScoreInfo"),
        pydantic.Field(
            alias="matchedScoreInfo",
            description="Detailed debug information about computation of trusted anchors match. Populated only when --anchorspam_penalizer_debug=true",
        ),
    ] = None
    """
    Detailed debug information about computation of trusted anchors match. Populated only when --anchorspam_penalizer_debug=true
    """

    phrases_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phrasesScore"),
        pydantic.Field(alias="phrasesScore", description="Count of anchors classified as spam using anchor text."),
    ] = None
    """
    Count of anchors classified as spam using anchor text.
    """

    site: typing.Optional[str] = pydantic.Field(default=None)
    """
    Site name from anchor.source().site().
    """

    text: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Tokenized text of all anchors from the site.
    """

    trusted_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trustedScore"),
        pydantic.Field(
            alias="trustedScore", description="Fraction of pages with newsy anchors on the site, >0 for trusted sites."
        ),
    ] = None
    """
    Fraction of pages with newsy anchors on the site, >0 for trusted sites.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
