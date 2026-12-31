

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_name_component import ReleaseNameComponent


class ReleaseNameDocument(UniversalBaseModel):
    components: typing_extensions.Annotated[
        typing.List[ReleaseNameComponent], FieldMetadata(alias="Components"), pydantic.Field(alias="Components")
    ]
    version: typing_extensions.Annotated[str, FieldMetadata(alias="Version"), pydantic.Field(alias="Version")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
