

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClientSearchPolicy(UniversalBaseModel):
    client: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Client"), pydantic.Field(alias="Client")
    ] = None
    skip: typing_extensions.Annotated[bool, FieldMetadata(alias="Skip"), pydantic.Field(alias="Skip")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
