

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScreeningConfiguration(UniversalBaseModel):
    screening_mode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="screeningMode"), pydantic.Field(alias="screeningMode")
    ] = None
    palette: typing.Optional[str] = None
    image_mode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imageMode"), pydantic.Field(alias="imageMode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
