

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .operator import Operator
from .property import Property
from .template_condition_templates import TemplateConditionTemplates


class TemplateCondition(UniversalBaseModel):
    """
    A "Condition" without target.
    """

    template_condition_id: typing.Optional[str] = None
    operator: typing.Optional[Operator] = None
    property: typing.Optional[Property] = None
    templates: typing.Optional[TemplateConditionTemplates] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
