

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .one_time_address import OneTimeAddress
from .transfer_peer_path import TransferPeerPath


class DestinationTransferPeerPath(TransferPeerPath):
    one_time_address: typing_extensions.Annotated[
        typing.Optional[OneTimeAddress], FieldMetadata(alias="oneTimeAddress"), pydantic.Field(alias="oneTimeAddress")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
