

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_alerts_request_conditions_item_operator import PostAlertsRequestConditionsItemOperator
from .post_alerts_request_conditions_item_property import PostAlertsRequestConditionsItemProperty


class PostAlertsRequestConditionsItem(UniversalBaseModel):
    property: typing.Optional[PostAlertsRequestConditionsItemProperty] = None
    operator: typing.Optional[PostAlertsRequestConditionsItemOperator] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
