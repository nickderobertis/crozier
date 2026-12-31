

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .io_fog_type import IoFogType


class IoFogTypesResponse(UniversalBaseModel):
    fog_types: typing_extensions.Annotated[
        typing.Optional[typing.List[IoFogType]], FieldMetadata(alias="fogTypes"), pydantic.Field(alias="fogTypes")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
