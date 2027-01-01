

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .org_patch_execution_status import OrgPatchExecutionStatus
from .patch_field_diff import PatchFieldDiff


class OrgPatchExecution(UniversalBaseModel):
    patch_id: typing.Optional[str] = None
    version: typing.Optional[int] = None
    org_id: typing.Optional[str] = None
    org_name: typing.Optional[str] = None
    dest_blueprint_id: typing.Optional[str] = None
    status: typing.Optional[OrgPatchExecutionStatus] = None
    error: typing.Optional[str] = None
    applied_at: typing.Optional[dt.datetime] = None
    retries: typing.Optional[int] = None
    changes_applied: typing.Optional[typing.List[PatchFieldDiff]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
