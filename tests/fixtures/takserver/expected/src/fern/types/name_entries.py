

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .name_entry import NameEntry


class NameEntries(UniversalBaseModel):
    name_entry: typing_extensions.Annotated[
        typing.Optional[typing.List[NameEntry]], FieldMetadata(alias="nameEntry"), pydantic.Field(alias="nameEntry")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
