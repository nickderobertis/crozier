

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .input import Input


class InputMetric(UniversalBaseModel):
    id: typing.Optional[str] = None
    input: typing.Optional[Input] = None
    reads_received: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="readsReceived"), pydantic.Field(alias="readsReceived")
    ] = None
    messages_received: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="messagesReceived"), pydantic.Field(alias="messagesReceived")
    ] = None
    num_clients: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numClients"), pydantic.Field(alias="numClients")
    ] = None
    bytes_recieved: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="bytesRecieved"), pydantic.Field(alias="bytesRecieved")
    ] = None
    bytes_recieveds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="bytesRecieveds"), pydantic.Field(alias="bytesRecieveds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
