

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DlnaStatus(UniversalBaseModel):
    state: str
    position_sec: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="positionSec"), pydantic.Field(alias="positionSec")
    ] = None
    duration_sec: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="durationSec"), pydantic.Field(alias="durationSec")
    ] = None
    uri: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
