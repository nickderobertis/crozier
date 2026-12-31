

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goal_availability import GoalAvailability
from .operation_lifecycle import OperationLifecycle
from .required_action import RequiredAction
from .tracker_lane_outcome import TrackerLaneOutcome
from .workflow_disposition import WorkflowDisposition
from .workflow_event import WorkflowEvent
from .workflow_exact_refs import WorkflowExactRefs


class WorkflowContinuation(UniversalBaseModel):
    available_goals: typing_extensions.Annotated[
        typing.List[GoalAvailability], FieldMetadata(alias="availableGoals"), pydantic.Field(alias="availableGoals")
    ]
    disposition: WorkflowDisposition
    events: typing.Optional[typing.List[WorkflowEvent]] = None
    lifecycle: OperationLifecycle
    refs: WorkflowExactRefs
    required_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[RequiredAction]],
        FieldMetadata(alias="requiredActions"),
        pydantic.Field(alias="requiredActions"),
    ] = None
    tracker_outcomes: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerLaneOutcome]],
        FieldMetadata(alias="trackerOutcomes"),
        pydantic.Field(alias="trackerOutcomes"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
