

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrackerCatalogField(UniversalBaseModel):
    activation: bool
    default: typing.Any
    key: str
    yaml_key: typing_extensions.Annotated[str, FieldMetadata(alias="yamlKey"), pydantic.Field(alias="yamlKey")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
