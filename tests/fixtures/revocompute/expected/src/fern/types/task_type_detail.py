

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .input_workspace import InputWorkspace
from .runner_access import RunnerAccess
from .task_input_role import TaskInputRole


class TaskTypeDetail(UniversalBaseModel):
    name: str
    display_name: str
    category: str
    summary: str
    use_when: str
    input_summary: str
    output_summary: str
    considerations: typing.List[str]
    runtime_family: typing.Optional[str] = None
    gpus: typing.Optional[bool] = None
    requires_network: typing.Optional[bool] = None
    inputs: typing.Optional[typing.List[TaskInputRole]] = None
    access: RunnerAccess
    detail_url: typing.Optional[str] = None
    parameters_url: str
    stage_markers: typing.Optional[typing.Dict[str, str]] = None
    max_request_bytes: typing.Optional[int] = None
    input_workspace: typing.Optional[InputWorkspace] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
