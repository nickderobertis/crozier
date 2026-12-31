

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PlaylistInstruction(UniversalBaseModel):
    selected: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Selected"), pydantic.Field(alias="Selected")
    ]
    set_: typing_extensions.Annotated[bool, FieldMetadata(alias="Set"), pydantic.Field(alias="Set")]
    use_all: typing_extensions.Annotated[bool, FieldMetadata(alias="UseAll"), pydantic.Field(alias="UseAll")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
