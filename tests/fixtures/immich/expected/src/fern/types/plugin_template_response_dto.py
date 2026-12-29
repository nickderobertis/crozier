

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .plugin_template_step_response_dto import PluginTemplateStepResponseDto
from .workflow_trigger import WorkflowTrigger


class PluginTemplateResponseDto(UniversalBaseModel):
    description: str = pydantic.Field()
    """
    Template description
    """

    key: str = pydantic.Field()
    """
    Template key (unique across all templates)
    """

    steps: typing.List[PluginTemplateStepResponseDto] = pydantic.Field()
    """
    Workflow steps
    """

    title: str = pydantic.Field()
    """
    Template title
    """

    trigger: WorkflowTrigger = pydantic.Field()
    """
    Workflow trigger
    """

    ui_hints: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="uiHints"),
        pydantic.Field(alias="uiHints", description='Ui hints, for example "smart-album"'),
    ]
    """
    Ui hints, for example "smart-album"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
