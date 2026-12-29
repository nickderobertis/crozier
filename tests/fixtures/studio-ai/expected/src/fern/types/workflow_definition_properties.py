

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workflow_definition_properties_description import WorkflowDefinitionPropertiesDescription
from .workflow_definition_properties_id import WorkflowDefinitionPropertiesId
from .workflow_definition_properties_name import WorkflowDefinitionPropertiesName
from .workflow_definition_properties_steps import WorkflowDefinitionPropertiesSteps


class WorkflowDefinitionProperties(UniversalBaseModel):
    id: typing.Optional[WorkflowDefinitionPropertiesId] = None
    name: typing.Optional[WorkflowDefinitionPropertiesName] = None
    description: typing.Optional[WorkflowDefinitionPropertiesDescription] = None
    steps: typing.Optional[WorkflowDefinitionPropertiesSteps] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
