

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_id import BlueprintId
from .blueprint_patch_status import BlueprintPatchStatus
from .patch_resource_diff import PatchResourceDiff


class BlueprintPatch(UniversalBaseModel):
    patch_id: typing.Optional[str] = None
    version: typing.Optional[int] = None
    blueprint_id: typing.Optional[BlueprintId] = None
    rollout_id: typing.Optional[str] = None
    source_org_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    status: typing.Optional[BlueprintPatchStatus] = None
    resources: typing.Optional[typing.List[PatchResourceDiff]] = None
    changelog: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    applied_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
