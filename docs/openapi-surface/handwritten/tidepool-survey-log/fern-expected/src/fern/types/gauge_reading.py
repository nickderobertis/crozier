

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GaugeReading(UniversalBaseModel):
    entry_type: typing_extensions.Annotated[str, FieldMetadata(alias="entryType"), pydantic.Field(alias="entryType")]
    gauge: typing.Optional[str] = None
    centimetres: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
