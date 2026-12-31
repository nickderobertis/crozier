

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .network import Network
from .regex_address_two import RegexAddressTwo
from .transaction_send_query_cluster import TransactionSendQueryCluster


class TransactionSendQuery(UniversalBaseModel):
    from_: typing_extensions.Annotated[
        typing.Optional[RegexAddressTwo], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    to: typing.Optional[RegexAddressTwo] = None
    amount: typing.Optional[str] = None
    network: typing.Optional[Network] = None
    cluster: typing.Optional[TransactionSendQueryCluster] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
