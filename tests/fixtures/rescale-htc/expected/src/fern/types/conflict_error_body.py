

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConflictErrorBody(UniversalBaseModel):
    error_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="errorType"), pydantic.Field(alias="errorType")
    ] = None
    error_description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="errorDescription"), pydantic.Field(alias="errorDescription")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
