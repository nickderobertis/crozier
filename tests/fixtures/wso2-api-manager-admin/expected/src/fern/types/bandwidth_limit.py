

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .throttle_limit import ThrottleLimit


class BandwidthLimit(ThrottleLimit):
    data_amount: typing_extensions.Annotated[int, FieldMetadata(alias="dataAmount"), pydantic.Field(alias="dataAmount")]
    data_unit: typing_extensions.Annotated[str, FieldMetadata(alias="dataUnit"), pydantic.Field(alias="dataUnit")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
