

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TravelRuleTransactionBlockchainInfo(UniversalBaseModel):
    tx_hash: typing_extensions.Annotated[str, FieldMetadata(alias="txHash"), pydantic.Field(alias="txHash")]
    origin: str
    destination: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
