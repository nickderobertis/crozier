

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .participant_withdraw_request_data_attributes import ParticipantWithdrawRequestDataAttributes
from .participant_withdraw_request_data_type import ParticipantWithdrawRequestDataType


class ParticipantWithdrawRequestData(UniversalBaseModel):
    """
    A participant withdrawal
    """

    type: ParticipantWithdrawRequestDataType
    attributes: ParticipantWithdrawRequestDataAttributes = pydantic.Field()
    """
    A participant withdrawal action
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
