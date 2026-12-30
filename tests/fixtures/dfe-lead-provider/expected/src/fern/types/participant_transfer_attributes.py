

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .participant_transfers_transfer import ParticipantTransfersTransfer


class ParticipantTransferAttributes(UniversalBaseModel):
    transfers: typing.Optional[typing.List[ParticipantTransfersTransfer]] = None
    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the participant transfer was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
