

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingDocjoinerAnchorPhraseSpamInfo(UniversalBaseModel):
    """
    Following signals identify spike of spammy anchor phrases. Anchors created during the spike are tagged with LINK_SPAM_PHRASE_SPIKE.
    """

    phrase_anchor_spam_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseAnchorSpamCount"),
        pydantic.Field(
            alias="phraseAnchorSpamCount",
            description="How many spam phrases found in the anchors among unique domains.",
        ),
    ] = None
    """
    How many spam phrases found in the anchors among unique domains.
    """

    phrase_anchor_spam_days: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseAnchorSpamDays"),
        pydantic.Field(
            alias="phraseAnchorSpamDays", description="Over how many days 80% of these phrases were discovered."
        ),
    ] = None
    """
    Over how many days 80% of these phrases were discovered.
    """

    phrase_anchor_spam_demoted: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="phraseAnchorSpamDemoted"),
        pydantic.Field(alias="phraseAnchorSpamDemoted", description="Total number of demoted anchors."),
    ] = None
    """
    Total number of demoted anchors.
    """

    phrase_anchor_spam_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="phraseAnchorSpamEnd"),
        pydantic.Field(alias="phraseAnchorSpamEnd", description="Time when anchor spam spike ended with padding."),
    ] = None
    """
    Time when anchor spam spike ended with padding.
    """

    phrase_anchor_spam_fraq: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseAnchorSpamFraq"),
        pydantic.Field(
            alias="phraseAnchorSpamFraq", description="Spam phrases fraction of all anchors of the document."
        ),
    ] = None
    """
    Spam phrases fraction of all anchors of the document.
    """

    phrase_anchor_spam_penalty: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseAnchorSpamPenalty"),
        pydantic.Field(alias="phraseAnchorSpamPenalty", description="Combined penalty for anchor demotion."),
    ] = None
    """
    Combined penalty for anchor demotion.
    """

    phrase_anchor_spam_processed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="phraseAnchorSpamProcessed"),
        pydantic.Field(alias="phraseAnchorSpamProcessed", description="Total number of observed anchors."),
    ] = None
    """
    Total number of observed anchors.
    """

    phrase_anchor_spam_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="phraseAnchorSpamRate"),
        pydantic.Field(alias="phraseAnchorSpamRate", description="Average daily rate of spam anchor discovery."),
    ] = None
    """
    Average daily rate of spam anchor discovery.
    """

    phrase_anchor_spam_start: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="phraseAnchorSpamStart"),
        pydantic.Field(alias="phraseAnchorSpamStart", description="Time when anchor spam spike started with padding."),
    ] = None
    """
    Time when anchor spam spike started with padding.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
