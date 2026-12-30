

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .template_condition_templates_trigger import TemplateConditionTemplatesTrigger


class TemplateConditionTemplates(UniversalBaseModel):
    condition: typing.Optional[str] = None
    trigger: typing.Optional[TemplateConditionTemplatesTrigger] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
