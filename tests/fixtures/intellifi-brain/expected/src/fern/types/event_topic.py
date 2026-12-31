

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_topic_action import EventTopicAction
from .event_topic_argument import EventTopicArgument
from .event_topic_resource_type import EventTopicResourceType
from .id_read_only import IdReadOnly
from .url import Url


class EventTopic(UniversalBaseModel):
    action: typing.Optional[EventTopicAction] = None
    arguments: typing.Optional[EventTopicArgument] = None
    resource_id: typing.Optional[IdReadOnly] = None
    resource_type: typing.Optional[EventTopicResourceType] = None
    resource_url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
