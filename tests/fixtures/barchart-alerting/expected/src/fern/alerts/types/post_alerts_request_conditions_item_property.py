

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_alerts_request_conditions_item_property_target import PostAlertsRequestConditionsItemPropertyTarget


class PostAlertsRequestConditionsItemProperty(UniversalBaseModel):
    property_id: typing.Optional[int] = None
    target: typing.Optional[PostAlertsRequestConditionsItemPropertyTarget] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
