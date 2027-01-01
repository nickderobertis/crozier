

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .change_request_approval import ChangeRequestApproval
from .change_request_group_assignment import ChangeRequestGroupAssignment
from .update_change_request_feature_state import UpdateChangeRequestFeatureState
from .version_change_set import VersionChangeSet


class PatchedChangeRequestUpdate(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    feature_states: typing.Optional[typing.List[UpdateChangeRequestFeatureState]] = None
    deleted_at: typing.Optional[dt.datetime] = None
    environment: typing.Optional[int] = None
    committed_at: typing.Optional[dt.datetime] = None
    approvals: typing.Optional[typing.List[ChangeRequestApproval]] = None
    user: typing.Optional[int] = None
    committed_by: typing.Optional[int] = None
    group_assignments: typing.Optional[typing.List[ChangeRequestGroupAssignment]] = None
    environment_feature_versions: typing.Optional[typing.List[str]] = None
    change_sets: typing.Optional[typing.List[VersionChangeSet]] = None
    ignore_conflicts: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
