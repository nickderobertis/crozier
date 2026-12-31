

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_error_detail import PublicErrorDetail
from .public_error_inner_error import PublicErrorInnerError


class PublicError(UniversalBaseModel):
    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Represents the error code
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    details: typing.Optional[typing.List[PublicErrorDetail]] = pydantic.Field(default=None)
    """
    Details of the error
    """

    inner_error: typing_extensions.Annotated[
        typing.Optional[PublicErrorInnerError],
        FieldMetadata(alias="innerError"),
        pydantic.Field(alias="innerError", description="Details of the inner error"),
    ] = None
    """
    Details of the inner error
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A non-localized message for the developer
    """

    target: typing.Optional[str] = pydantic.Field(default=None)
    """
    The target of the error
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
