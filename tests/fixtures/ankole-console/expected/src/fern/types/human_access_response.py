

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .access_history_item import AccessHistoryItem
from .access_permission_review import AccessPermissionReview
from .access_restriction_item import AccessRestrictionItem
from .cleanup_job_item import CleanupJobItem
from .human_work_item import HumanWorkItem


class HumanAccessResponse(UniversalBaseModel):
    access_revoked_at: typing.Optional[str] = None
    access_version: int
    cleanup_jobs: typing.List[CleanupJobItem]
    history: typing.List[AccessHistoryItem]
    permission_review: AccessPermissionReview
    restrictions: typing.List[AccessRestrictionItem]
    status: str
    uid: str
    work: typing.List[HumanWorkItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
