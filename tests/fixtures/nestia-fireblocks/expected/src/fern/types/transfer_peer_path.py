

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .transfer_peer_path_sub_type import TransferPeerPathSubType
from .transfer_peer_path_type import TransferPeerPathType


class TransferPeerPath(UniversalBaseModel):
    type: TransferPeerPathType
    sub_type: typing_extensions.Annotated[
        typing.Optional[TransferPeerPathSubType], FieldMetadata(alias="subType"), pydantic.Field(alias="subType")
    ] = None
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    wallet_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="walletId"), pydantic.Field(alias="walletId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
