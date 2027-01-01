

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .destination_transfer_peer_path import DestinationTransferPeerPath


class TransactionRequestDestination(UniversalBaseModel):
    amount: typing.Optional[str] = None
    destination: typing.Optional[DestinationTransferPeerPath] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
