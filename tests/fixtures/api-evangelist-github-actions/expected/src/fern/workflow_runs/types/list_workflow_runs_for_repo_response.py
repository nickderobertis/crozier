

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.workflow_run import WorkflowRun


class ListWorkflowRunsForRepoResponse(UniversalBaseModel):
    total_count: typing.Optional[int] = None
    workflow_runs: typing.Optional[typing.List[WorkflowRun]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
