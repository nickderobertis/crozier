

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_docjoiner_anchor_trusted_info import IndexingDocjoinerAnchorTrustedInfo


class IndexingDocjoinerAnchorSpamInfo(UniversalBaseModel):
    """
    Following structure summarizes output of AnchorSpamPenalizer. Spammy anchors are tagged with LINK_SPAM_PHRASE_PENALIZER and demoted to SPAM locality in anchor-localizer.cc
    """

    anchor_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorEnd"),
        pydantic.Field(alias="anchorEnd", description="End date of the last anchor of the document."),
    ] = None
    """
    End date of the last anchor of the document.
    """

    anchor_fraq: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="anchorFraq"),
        pydantic.Field(alias="anchorFraq", description="Ratio of spam demoted period to all anchor period."),
    ] = None
    """
    Ratio of spam demoted period to all anchor period.
    """

    anchor_start: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorStart"),
        pydantic.Field(alias="anchorStart", description="Start date of the first anchor of the document."),
    ] = None
    """
    Start date of the first anchor of the document.
    """

    demoted: typing.Optional[int] = pydantic.Field(default=None)
    """
    Following field record details of anchor demotion in action. How many anchors were demoted.
    """

    demoted_all: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="demotedAll"),
        pydantic.Field(
            alias="demotedAll", description="Demoted all anchors in the period or only anchors classified as spam."
        ),
    ] = None
    """
    Demoted all anchors in the period or only anchors classified as spam.
    """

    demoted_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="demotedEnd"),
        pydantic.Field(alias="demotedEnd", description="End date of the demotion period."),
    ] = None
    """
    End date of the demotion period.
    """

    demoted_start: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="demotedStart"),
        pydantic.Field(alias="demotedStart", description="Start date of the demotion period."),
    ] = None
    """
    Start date of the demotion period.
    """

    phrase_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseCount"),
        pydantic.Field(
            alias="phraseCount",
            description="Following fields record signals used in anchor spam classification. How many spam phrases found in the anchors among unique domains.",
        ),
    ] = None
    """
    Following fields record signals used in anchor spam classification. How many spam phrases found in the anchors among unique domains.
    """

    phrase_days: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseDays"),
        pydantic.Field(alias="phraseDays", description="Over how many days 80% of these phrases were discovered."),
    ] = None
    """
    Over how many days 80% of these phrases were discovered.
    """

    phrase_fraq: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseFraq"),
        pydantic.Field(alias="phraseFraq", description="Spam phrases fraction of all anchors of the document."),
    ] = None
    """
    Spam phrases fraction of all anchors of the document.
    """

    phrase_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseRate"),
        pydantic.Field(alias="phraseRate", description="Average daily rate of spam anchor discovery."),
    ] = None
    """
    Average daily rate of spam anchor discovery.
    """

    processed: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of processed anchors.
    """

    sampled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if anchors were sampled during observation phrase.
    """

    sources: typing.Optional[typing.List[IndexingDocjoinerAnchorTrustedInfo]] = pydantic.Field(default=None)
    """
    Detailed information about trusted sources and match computation. Populated only when --anchorspam_penalizer_debug=true.
    """

    spam_debug_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="spamDebugInfo"),
        pydantic.Field(
            alias="spamDebugInfo", description="Additional debug information about computation of spam probability."
        ),
    ] = None
    """
    Additional debug information about computation of spam probability.
    """

    spam_penalty: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="spamPenalty"),
        pydantic.Field(alias="spamPenalty", description="Combined penalty for anchor demotion."),
    ] = None
    """
    Combined penalty for anchor demotion.
    """

    spam_probability: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="spamProbability"),
        pydantic.Field(alias="spamProbability", description="Predicted probability of spam."),
    ] = None
    """
    Predicted probability of spam.
    """

    trusted_demoted: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="trustedDemoted"),
        pydantic.Field(
            alias="trustedDemoted", description="Number of trusted anchors used in computation of spam probability."
        ),
    ] = None
    """
    Number of trusted anchors used in computation of spam probability.
    """

    trusted_examples: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="trustedExamples"),
        pydantic.Field(alias="trustedExamples", description="Examples of trusted sources."),
    ] = None
    """
    Examples of trusted sources.
    """

    trusted_matching: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="trustedMatching"),
        pydantic.Field(
            alias="trustedMatching", description="Number of trusted anchors with anchor text matching spam terms."
        ),
    ] = None
    """
    Number of trusted anchors with anchor text matching spam terms.
    """

    trusted_target: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="trustedTarget"),
        pydantic.Field(
            alias="trustedTarget",
            description="Following fields record details about trusted anchors True if is this URL is on trusted source.",
        ),
    ] = None
    """
    Following fields record details about trusted anchors True if is this URL is on trusted source.
    """

    trusted_total: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="trustedTotal"),
        pydantic.Field(alias="trustedTotal", description="Total number of trusted sources for this URL."),
    ] = None
    """
    Total number of trusted sources for this URL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
