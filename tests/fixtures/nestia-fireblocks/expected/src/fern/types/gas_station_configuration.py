

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GasStationConfiguration(UniversalBaseModel):
    gas_threshold: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gasThreshold"), pydantic.Field(alias="gasThreshold")
    ] = None
    gas_cap: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gasCap"), pydantic.Field(alias="gasCap")
    ] = None
    max_gas_price: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="maxGasPrice"), pydantic.Field(alias="maxGasPrice")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
