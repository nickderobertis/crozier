

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .volume_mapping_request import VolumeMappingRequest


class VolumeMappingResponse(UniversalBaseModel):
    volume_mappings: typing_extensions.Annotated[
        typing.Optional[typing.List[VolumeMappingRequest]],
        FieldMetadata(alias="volumeMappings"),
        pydantic.Field(alias="volumeMappings"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
