

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .change_request_approval import ChangeRequestApproval
from .change_request_group_assignment import ChangeRequestGroupAssignment
from .change_request_segment import ChangeRequestSegment


class PatchedProjectChangeRequest(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    approvals: typing.Optional[typing.List[ChangeRequestApproval]] = None
    committed_at: typing.Optional[dt.datetime] = None
    committed_by: typing.Optional[int] = None
    created_at: typing.Optional[dt.datetime] = None
    deleted_at: typing.Optional[dt.datetime] = None
    description: typing.Optional[str] = None
    group_assignments: typing.Optional[typing.List[ChangeRequestGroupAssignment]] = None
    project_id: typing.Optional[int] = None
    segments: typing.Optional[typing.List[ChangeRequestSegment]] = None
    title: typing.Optional[str] = None
    updated_at: typing.Optional[dt.datetime] = None
    user: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
