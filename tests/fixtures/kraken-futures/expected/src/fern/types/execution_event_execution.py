

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .execution_data import ExecutionData


class ExecutionEventExecution(UniversalBaseModel):
    taker_reduced_quantity: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="takerReducedQuantity"), pydantic.Field(alias="takerReducedQuantity")
    ] = None
    execution: typing.Optional[ExecutionData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
