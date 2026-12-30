

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Crl(UniversalBaseModel):
    name: typing.Optional[str] = None
    crl_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="crlFile"), pydantic.Field(alias="crlFile")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
