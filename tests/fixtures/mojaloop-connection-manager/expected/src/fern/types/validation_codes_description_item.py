

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .validation_codes import ValidationCodes


class ValidationCodesDescriptionItem(UniversalBaseModel):
    validation_code: typing_extensions.Annotated[
        typing.Optional[ValidationCodes], FieldMetadata(alias="validationCode"), pydantic.Field(alias="validationCode")
    ] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
