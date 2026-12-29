

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_templates_request_conditions_item_operator import PostTemplatesRequestConditionsItemOperator
from .post_templates_request_conditions_item_property import PostTemplatesRequestConditionsItemProperty


class PostTemplatesRequestConditionsItem(UniversalBaseModel):
    property: typing.Optional[PostTemplatesRequestConditionsItemProperty] = None
    operator: typing.Optional[PostTemplatesRequestConditionsItemOperator] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
