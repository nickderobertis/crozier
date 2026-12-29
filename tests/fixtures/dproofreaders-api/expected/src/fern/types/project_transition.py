

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_transition_event_type import ProjectTransitionEventType


class ProjectTransition(UniversalBaseModel):
    timestamp: str
    event_type: ProjectTransitionEventType = pydantic.Field()
    """
    <dl> <dt>creation</dt> <dd>Project created</dd> <dt>transition</dt> <dd>Project moves between two stages, eg P3.proj_waiting to P3.proj_avail</dd> <dt>archive</dt> <dd>Project content has been archived and is no longer directly accessible</dd> </dl>
    """

    details: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
