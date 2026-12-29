

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .participant_change_schedule_request_data_attributes import ParticipantChangeScheduleRequestDataAttributes
from .participant_change_schedule_request_data_type import ParticipantChangeScheduleRequestDataType


class ParticipantChangeScheduleRequestData(UniversalBaseModel):
    """
    The change schedule request for a participant
    """

    type: ParticipantChangeScheduleRequestDataType
    attributes: ParticipantChangeScheduleRequestDataAttributes = pydantic.Field()
    """
    A participant change schedule action
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
