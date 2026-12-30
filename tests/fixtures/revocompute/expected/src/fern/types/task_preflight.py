

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preflight_admission import PreflightAdmission
from .preflight_finding import PreflightFinding
from .task_preflight_contract import TaskPreflightContract
from .task_preflight_inputs_item import TaskPreflightInputsItem
from .task_preflight_security import TaskPreflightSecurity


class TaskPreflight(UniversalBaseModel):
    valid: bool
    security: TaskPreflightSecurity
    contract: TaskPreflightContract
    admission: PreflightAdmission
    normalized_params: typing.Dict[str, typing.Any]
    inputs: typing.List[TaskPreflightInputsItem]
    warnings: typing.List[PreflightFinding]
    errors: typing.List[PreflightFinding]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
