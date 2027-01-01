

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExchangeAsset(UniversalBaseModel):
    id: typing.Optional[str] = None
    balance: typing.Optional[str] = None
    locked_amount: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lockedAmount"), pydantic.Field(alias="lockedAmount")
    ] = None
    total: typing.Optional[str] = None
    available: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
