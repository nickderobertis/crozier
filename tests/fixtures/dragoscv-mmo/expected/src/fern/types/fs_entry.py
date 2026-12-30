

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FsEntry(UniversalBaseModel):
    name: str
    path: str
    has_children: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasChildren"), pydantic.Field(alias="hasChildren")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
