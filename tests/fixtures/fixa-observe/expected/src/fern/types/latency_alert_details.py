

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .latency_alert_details_cooldown_period import LatencyAlertDetailsCooldownPeriod
from .latency_alert_details_lookback_period import LatencyAlertDetailsLookbackPeriod
from .latency_alert_details_percentile import LatencyAlertDetailsPercentile


class LatencyAlertDetails(UniversalBaseModel):
    lookback_period: typing_extensions.Annotated[
        LatencyAlertDetailsLookbackPeriod, FieldMetadata(alias="lookbackPeriod"), pydantic.Field(alias="lookbackPeriod")
    ]
    cooldown_period: typing_extensions.Annotated[
        LatencyAlertDetailsCooldownPeriod, FieldMetadata(alias="cooldownPeriod"), pydantic.Field(alias="cooldownPeriod")
    ]
    last_alerted: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="lastAlerted"),
        pydantic.Field(alias="lastAlerted", description="Last time this alert was triggered"),
    ]
    """
    Last time this alert was triggered
    """

    percentile: LatencyAlertDetailsPercentile = pydantic.Field()
    """
    Percentile threshold for latency
    """

    threshold: float = pydantic.Field()
    """
    Latency threshold in milliseconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
