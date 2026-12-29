

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .name_entries import NameEntries


class CertificateConfig(UniversalBaseModel):
    name_entries: typing_extensions.Annotated[
        typing.Optional[NameEntries], FieldMetadata(alias="nameEntries"), pydantic.Field(alias="nameEntries")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
