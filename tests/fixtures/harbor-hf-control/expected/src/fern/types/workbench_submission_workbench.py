

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workbench_recipe import WorkbenchRecipe
from .workbench_submission_workbench_harbor_agent import WorkbenchSubmissionWorkbenchHarborAgent


class WorkbenchSubmissionWorkbench(UniversalBaseModel):
    recipe: WorkbenchRecipe
    setup_test_id: str
    harbor_agent: typing.Optional[WorkbenchSubmissionWorkbenchHarborAgent] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
