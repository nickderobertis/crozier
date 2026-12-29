

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .participant_transfers_transfer_joining import ParticipantTransfersTransferJoining
from .participant_transfers_transfer_leaving import ParticipantTransfersTransferLeaving
from .participant_transfers_transfer_status import ParticipantTransfersTransferStatus
from .participant_transfers_transfer_transfer_type import ParticipantTransfersTransferTransferType


class ParticipantTransfersTransfer(UniversalBaseModel):
    """
    A participant transfer, transfer
    """

    training_record_id: str = pydantic.Field()
    """
    The unique identifier of this participant's training record. Should the DfE dedupe a participant, this value will not change.
    """

    transfer_type: ParticipantTransfersTransferTransferType = pydantic.Field()
    """
    The type of transfer between schools
    """

    status: ParticipantTransfersTransferStatus = pydantic.Field()
    """
    The status of the transfer, if both leaving and joining SIT have completed their journeys or only one has
    """

    created_at: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The date and time the participant transfer was created
    """

    leaving: ParticipantTransfersTransferLeaving
    joining: typing.Optional[ParticipantTransfersTransferJoining] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
