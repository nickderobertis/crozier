

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Group(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    device_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="deviceIds"), pydantic.Field(alias="deviceIds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
