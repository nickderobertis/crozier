

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.trigger_inlet import TriggerInlet
from .list_trigger_inbound_response_mail import ListTriggerInboundResponseMail


class ListTriggerInboundResponse(UniversalBaseModel):
    items: typing.List[TriggerInlet]
    mail: ListTriggerInboundResponseMail

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
