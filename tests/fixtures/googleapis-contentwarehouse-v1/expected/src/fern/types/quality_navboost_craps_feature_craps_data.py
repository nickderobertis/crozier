

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_navboost_craps_craps_click_signals import QualityNavboostCrapsCrapsClickSignals
from .quality_navboost_glue_voter_token_bitmap_message import QualityNavboostGlueVoterTokenBitmapMessage


class QualityNavboostCrapsFeatureCrapsData(UniversalBaseModel):
    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country, like "us". If not present, it's an aggregation for all countries. This is the same format as one used in Glue.
    """

    device: typing.Optional[str] = pydantic.Field(default=None)
    """
    Device, like "m". If not present, it's an aggregation for all devices. "m" - mobile devices. "d" - destop devices.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Language, like "en". If not present, it's an aggregation for all languages. This is the same format as one used in Glue.
    """

    location_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="locationId"),
        pydantic.Field(
            alias="locationId",
            description="Location id for metro and city. If not present, it's an aggregation for all locations within current country.",
        ),
    ] = None
    """
    Location id for metro and city. If not present, it's an aggregation for all locations within current country.
    """

    signals: typing.Optional[QualityNavboostCrapsCrapsClickSignals] = pydantic.Field(default=None)
    """
    CRAPS Signals for the locale.
    """

    voter_token_bitmap: typing_extensions.Annotated[
        typing.Optional[QualityNavboostGlueVoterTokenBitmapMessage],
        FieldMetadata(alias="voterTokenBitmap"),
        pydantic.Field(
            alias="voterTokenBitmap",
            description="The set of voter tokens of the sessions that contributed to this feature's stats. Voter tokens are not unique per user, so it is a lower bound on the number of distinct users. Used for privacy-related filtering.",
        ),
    ] = None
    """
    The set of voter tokens of the sessions that contributed to this feature's stats. Voter tokens are not unique per user, so it is a lower bound on the number of distinct users. Used for privacy-related filtering.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
