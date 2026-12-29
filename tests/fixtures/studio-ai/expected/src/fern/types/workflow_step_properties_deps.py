

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workflow_step_properties_deps_items import WorkflowStepPropertiesDepsItems


class WorkflowStepPropertiesDeps(UniversalBaseModel):
    type: typing.Optional[str] = None
    items: typing.Optional[WorkflowStepPropertiesDepsItems] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
