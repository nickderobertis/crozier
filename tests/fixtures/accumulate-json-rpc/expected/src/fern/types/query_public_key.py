

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bytes import Bytes
from .query_public_key_query_type import QueryPublicKeyQueryType
from .signature_type import SignatureType


class QueryPublicKey(UniversalBaseModel):
    query_type: typing_extensions.Annotated[
        QueryPublicKeyQueryType, FieldMetadata(alias="queryType"), pydantic.Field(alias="queryType")
    ]
    public_key: typing_extensions.Annotated[
        typing.Optional[Bytes], FieldMetadata(alias="publicKey"), pydantic.Field(alias="publicKey")
    ] = None
    type: typing.Optional[SignatureType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
