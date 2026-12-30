

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_attribute import IdAttribute
from .participant_transfer_attributes import ParticipantTransferAttributes
from .participant_transfer_type import ParticipantTransferType


class ParticipantTransfer(UniversalBaseModel):
    """
    A participant transfer
    """

    id: IdAttribute
    type: ParticipantTransferType = pydantic.Field()
    """
    The data type.
    """

    attributes: ParticipantTransferAttributes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
