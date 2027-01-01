

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Term(UniversalBaseModel):
    network_connection_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="networkConnectionId"), pydantic.Field(alias="networkConnectionId")
    ] = None
    outgoing: typing.Optional[bool] = None
    asset: typing.Optional[str] = None
    amount: typing.Optional[str] = None
    note: typing.Optional[str] = None
    operation: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
