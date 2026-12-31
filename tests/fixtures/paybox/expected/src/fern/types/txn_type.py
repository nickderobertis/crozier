

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .network import Network
from .txn_type_cluster import TxnTypeCluster


class TxnType(UniversalBaseModel):
    id: typing.Optional[str] = None
    time: typing.Optional[str] = None
    client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId")
    ] = None
    block_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="blockTime"), pydantic.Field(alias="blockTime")
    ] = None
    amount: typing.Optional[float] = None
    fee: typing.Optional[float] = None
    from_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    to: typing.Optional[str] = None
    post_balances: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="postBalances"), pydantic.Field(alias="postBalances")
    ] = None
    pre_balances: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="preBalances"), pydantic.Field(alias="preBalances")
    ] = None
    recent_blockhash: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="recentBlockhash"), pydantic.Field(alias="recentBlockhash")
    ] = None
    signature: typing.Optional[typing.List[str]] = None
    network: typing.Optional[Network] = None
    slot: typing.Optional[float] = None
    nonce: typing.Optional[float] = None
    chain_id: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="chainId"), pydantic.Field(alias="chainId")
    ] = None
    cluster: typing.Optional[TxnTypeCluster] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
