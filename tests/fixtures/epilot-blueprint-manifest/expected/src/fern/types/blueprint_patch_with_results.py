

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .blueprint_patch import BlueprintPatch
from .org_patch_execution import OrgPatchExecution


class BlueprintPatchWithResults(BlueprintPatch):
    org_results: typing.Optional[typing.List[OrgPatchExecution]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
