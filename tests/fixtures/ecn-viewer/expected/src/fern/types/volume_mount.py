

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VolumeMount(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    secret_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="secretName"), pydantic.Field(alias="secretName")
    ] = None
    config_map_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="configMapName"), pydantic.Field(alias="configMapName")
    ] = None
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
