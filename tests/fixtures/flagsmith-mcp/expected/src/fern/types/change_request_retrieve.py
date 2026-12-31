

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .change_request_approval import ChangeRequestApproval
from .change_request_group_assignment import ChangeRequestGroupAssignment
from .conflict import Conflict
from .create_change_request_feature_state import CreateChangeRequestFeatureState
from .environment_feature_version_change_request import EnvironmentFeatureVersionChangeRequest
from .segment import Segment
from .version_change_set import VersionChangeSet


class ChangeRequestRetrieve(UniversalBaseModel):
    id: typing.Optional[int] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    environment: typing.Optional[int] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    feature_states: typing.List[CreateChangeRequestFeatureState]
    user: typing.Optional[int] = None
    committed_at: typing.Optional[dt.datetime] = None
    committed_by: typing.Optional[int] = None
    deleted_at: typing.Optional[dt.datetime] = None
    approvals: typing.List[ChangeRequestApproval]
    is_approved: typing.Optional[str] = None
    is_committed: typing.Optional[str] = None
    group_assignments: typing.List[ChangeRequestGroupAssignment]
    environment_feature_versions: typing.List[EnvironmentFeatureVersionChangeRequest]
    segments: typing.List[Segment]
    change_sets: typing.Optional[typing.List[VersionChangeSet]] = None
    conflicts: typing.Optional[typing.List[Conflict]] = None
    ignore_conflicts: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
