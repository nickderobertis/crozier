

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .o_data_errors_error_details import ODataErrorsErrorDetails
from .o_data_errors_inner_error import ODataErrorsInnerError


class ODataErrorsMainError(UniversalBaseModel):
    code: str
    details: typing.Optional[typing.List[ODataErrorsErrorDetails]] = None
    inner_error: typing_extensions.Annotated[
        typing.Optional[ODataErrorsInnerError], FieldMetadata(alias="innerError"), pydantic.Field(alias="innerError")
    ] = None
    message: str
    target: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
