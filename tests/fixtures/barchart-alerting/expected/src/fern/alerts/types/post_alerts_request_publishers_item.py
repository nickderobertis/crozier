

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_alerts_request_publishers_item_type import PostAlertsRequestPublishersItemType


class PostAlertsRequestPublishersItem(UniversalBaseModel):
    publisher_id: typing.Optional[str] = None
    use_default_recipient: typing.Optional[bool] = None
    recipient: typing.Optional[str] = None
    format: typing.Optional[str] = None
    type: typing.Optional[PostAlertsRequestPublishersItemType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
