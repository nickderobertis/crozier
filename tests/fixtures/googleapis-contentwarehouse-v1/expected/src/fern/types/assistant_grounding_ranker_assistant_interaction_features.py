

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantGroundingRankerAssistantInteractionFeatures(UniversalBaseModel):
    time_decayed14d_half_life: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeDecayed14dHalfLife"),
        pydantic.Field(alias="timeDecayed14dHalfLife"),
    ] = None
    time_decayed1d_half_life: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeDecayed1dHalfLife"),
        pydantic.Field(alias="timeDecayed1dHalfLife", description="Frequency features."),
    ] = None
    """
    Frequency features.
    """

    time_decayed7d_half_life: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeDecayed7dHalfLife"),
        pydantic.Field(alias="timeDecayed7dHalfLife"),
    ] = None
    time_decayed_accepted14d_half_life: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeDecayedAccepted14dHalfLife"),
        pydantic.Field(alias="timeDecayedAccepted14dHalfLife"),
    ] = None
    time_decayed_auis14d_half_life: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeDecayedAuis14dHalfLife"),
        pydantic.Field(alias="timeDecayedAuis14dHalfLife"),
    ] = None
    time_decayed_canceled14d_half_life: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeDecayedCanceled14dHalfLife"),
        pydantic.Field(alias="timeDecayedCanceled14dHalfLife"),
    ] = None
    time_decayed_declined14d_half_life: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeDecayedDeclined14dHalfLife"),
        pydantic.Field(alias="timeDecayedDeclined14dHalfLife"),
    ] = None
    time_since_last_but_one_canceled_action_secs: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeSinceLastButOneCanceledActionSecs"),
        pydantic.Field(alias="timeSinceLastButOneCanceledActionSecs"),
    ] = None
    time_since_last_but_one_completed_action_secs: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeSinceLastButOneCompletedActionSecs"),
        pydantic.Field(alias="timeSinceLastButOneCompletedActionSecs"),
    ] = None
    time_since_last_but_two_canceled_action_secs: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeSinceLastButTwoCanceledActionSecs"),
        pydantic.Field(alias="timeSinceLastButTwoCanceledActionSecs"),
    ] = None
    time_since_last_but_two_completed_action_secs: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeSinceLastButTwoCompletedActionSecs"),
        pydantic.Field(alias="timeSinceLastButTwoCompletedActionSecs"),
    ] = None
    time_since_last_canceled_action_secs: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeSinceLastCanceledActionSecs"),
        pydantic.Field(alias="timeSinceLastCanceledActionSecs"),
    ] = None
    time_since_last_completed_action_secs: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeSinceLastCompletedActionSecs"),
        pydantic.Field(alias="timeSinceLastCompletedActionSecs", description="Recency features."),
    ] = None
    """
    Recency features.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
