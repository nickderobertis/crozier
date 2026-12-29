

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeviceConfiguration(UniversalBaseModel):
    palette: typing.Optional[str] = None
    range: typing.Optional[str] = None
    mode: typing.Optional[str] = None
    colorization_mode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="colorizationMode"), pydantic.Field(alias="colorizationMode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
