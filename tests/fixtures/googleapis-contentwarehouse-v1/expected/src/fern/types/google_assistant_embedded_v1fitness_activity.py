

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1fitness_activity_state import GoogleAssistantEmbeddedV1FitnessActivityState
from .google_assistant_embedded_v1fitness_activity_type import GoogleAssistantEmbeddedV1FitnessActivityType


class GoogleAssistantEmbeddedV1FitnessActivity(UniversalBaseModel):
    """
    Describes a particular fitness activity, its current state, and other data fields associated with that activity (e.g. elapsed time). LINT.IfChange
    """

    activity_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="activityId"),
        pydantic.Field(
            alias="activityId",
            description="Required A string key used as an identifier for this activity. This key needs to be unique amongst all activities on the device. The client can choose a mechanism of its choice to ensure this. If the server suggests an activity_id, the client can either use the suggestion or create a new unique activity_id of its choosing.",
        ),
    ] = None
    """
    Required A string key used as an identifier for this activity. This key needs to be unique amongst all activities on the device. The client can choose a mechanism of its choice to ensure this. If the server suggests an activity_id, the client can either use the suggestion or create a new unique activity_id of its choosing.
    """

    most_recent_start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mostRecentStartTime"),
        pydantic.Field(
            alias="mostRecentStartTime",
            description="DEPRECATED: The most recent time this activity was switched to the ACTIVE state.",
        ),
    ] = None
    """
    DEPRECATED: The most recent time this activity was switched to the ACTIVE state.
    """

    previously_accumulated_duration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="previouslyAccumulatedDuration"),
        pydantic.Field(
            alias="previouslyAccumulatedDuration",
            description="DEPRECATED: The total amount of time this activity has spent in the ACTIVE state until the most recent start time. The total time spent active may be computed by summing (now - most_recent_start_time) with previously_accumulated_duration.",
        ),
    ] = None
    """
    DEPRECATED: The total amount of time this activity has spent in the ACTIVE state until the most recent start time. The total time spent active may be computed by summing (now - most_recent_start_time) with previously_accumulated_duration.
    """

    state: typing.Optional[GoogleAssistantEmbeddedV1FitnessActivityState] = pydantic.Field(default=None)
    """
    The current state of this activity.
    """

    type: typing.Optional[GoogleAssistantEmbeddedV1FitnessActivityType] = pydantic.Field(default=None)
    """
    The type of activity being done.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
