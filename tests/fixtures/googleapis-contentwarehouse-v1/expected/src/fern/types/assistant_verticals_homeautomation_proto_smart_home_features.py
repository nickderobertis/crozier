

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantVerticalsHomeautomationProtoSmartHomeFeatures(UniversalBaseModel):
    """
    SmartHome feature flags that may be enabled per-item. LINT.IfChange
    """

    circadian_lighting_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="circadianLightingEnabled"),
        pydantic.Field(
            alias="circadianLightingEnabled",
            description="Flag indicating whether the background Circadian Lighting effect is enabled for a particular light (go/circadian-lighting-e2e).",
        ),
    ] = None
    """
    Flag indicating whether the background Circadian Lighting effect is enabled for a particular light (go/circadian-lighting-e2e).
    """

    energy_savings_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="energySavingsEnabled"),
        pydantic.Field(
            alias="energySavingsEnabled",
            description="Flag indicating whether automatic Energy Savings are enabled for this item.",
        ),
    ] = None
    """
    Flag indicating whether automatic Energy Savings are enabled for this item.
    """

    gentle_wakeup_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="gentleWakeupEnabled"),
        pydantic.Field(
            alias="gentleWakeupEnabled",
            description="Flag indicating whether Gentle Wake Up is enabled for this item (go/sleep-wake-design).",
        ),
    ] = None
    """
    Flag indicating whether Gentle Wake Up is enabled for this item (go/sleep-wake-design).
    """

    home_away_over_matter_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="homeAwayOverMatterEnabled"),
        pydantic.Field(
            alias="homeAwayOverMatterEnabled",
            description="Flag indicating whether the user has enabled / disabled sending Home/Away status updates to the device through the Google custom IntelligenceEvents Matter cluster. (go/google-clusters-design)",
        ),
    ] = None
    """
    Flag indicating whether the user has enabled / disabled sending Home/Away status updates to the device through the Google custom IntelligenceEvents Matter cluster. (go/google-clusters-design)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
