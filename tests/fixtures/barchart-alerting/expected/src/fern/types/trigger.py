

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trigger_trigger_additional_data import TriggerTriggerAdditionalData


class Trigger(UniversalBaseModel):
    """
    An alert trigger status shows status of alert trigger.
    """

    alert_id: str
    alert_name: str
    alert_system: str
    user_id: str
    trigger_date: str
    trigger_status: str
    trigger_status_date: str
    trigger_title: str
    trigger_description: str
    trigger_additional_data: typing.Optional[TriggerTriggerAdditionalData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
