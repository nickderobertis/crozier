

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_card_metadata_card_category import EnterpriseTopazSidekickCardMetadataCardCategory
from .enterprise_topaz_sidekick_card_metadata_chronology import EnterpriseTopazSidekickCardMetadataChronology
from .enterprise_topaz_sidekick_card_metadata_render_mode import EnterpriseTopazSidekickCardMetadataRenderMode
from .enterprise_topaz_sidekick_nlp_metadata import EnterpriseTopazSidekickNlpMetadata
from .enterprise_topaz_sidekick_ranking_params import EnterpriseTopazSidekickRankingParams


class EnterpriseTopazSidekickCardMetadata(UniversalBaseModel):
    """
    Card metadata.
    """

    card_category: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickCardMetadataCardCategory],
        FieldMetadata(alias="cardCategory"),
        pydantic.Field(
            alias="cardCategory",
            description="Declares a preference for how this card should be packed in MSCR. All cards in a response must correspond to a single category. As a result, cards may be dropped from the response if this field is set. Any card that does not match the category of the card with the highest priority in the response will be dropped.",
        ),
    ] = None
    """
    Declares a preference for how this card should be packed in MSCR. All cards in a response must correspond to a single category. As a result, cards may be dropped from the response if this field is set. Any card that does not match the category of the card with the highest priority in the response will be dropped.
    """

    card_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cardId"),
        pydantic.Field(
            alias="cardId",
            description="An ID to identify the card and match actions to it. Be thoughtful of new card IDs since actions will be associated to that ID. E.g., if two card IDs collide, the system will think that the actions have been applied to the same card. Similarly, if EAS can return multiple cards of the same type (e.g., Meetings), ensure that the card_id identifies a given instance of the card so that, e.g., dismissals only affect the dismissed card as opposed to affecting all meeting cards.",
        ),
    ] = None
    """
    An ID to identify the card and match actions to it. Be thoughtful of new card IDs since actions will be associated to that ID. E.g., if two card IDs collide, the system will think that the actions have been applied to the same card. Similarly, if EAS can return multiple cards of the same type (e.g., Meetings), ensure that the card_id identifies a given instance of the card so that, e.g., dismissals only affect the dismissed card as opposed to affecting all meeting cards.
    """

    chronology: typing.Optional[EnterpriseTopazSidekickCardMetadataChronology] = pydantic.Field(default=None)
    """
    Chronology.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="Debug info (only reported if request's debug_level > 0)."),
    ] = None
    """
    Debug info (only reported if request's debug_level > 0).
    """

    nlp_metadata: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickNlpMetadata],
        FieldMetadata(alias="nlpMetadata"),
        pydantic.Field(alias="nlpMetadata", description="Information about the NLP done to get the card."),
    ] = None
    """
    Information about the NLP done to get the card.
    """

    ranking_params: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickRankingParams],
        FieldMetadata(alias="rankingParams"),
        pydantic.Field(alias="rankingParams", description="Ranking params."),
    ] = None
    """
    Ranking params.
    """

    render_mode: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickCardMetadataRenderMode],
        FieldMetadata(alias="renderMode"),
        pydantic.Field(alias="renderMode", description="Render mode."),
    ] = None
    """
    Render mode.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
