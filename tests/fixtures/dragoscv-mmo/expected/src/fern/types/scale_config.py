

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScaleConfig(UniversalBaseModel):
    key_index: typing_extensions.Annotated[int, FieldMetadata(alias="keyIndex"), pydantic.Field(alias="keyIndex")]
    intervals: typing.Optional[typing.List[int]] = None
    amount: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
