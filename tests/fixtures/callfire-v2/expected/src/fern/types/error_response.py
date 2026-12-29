

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ErrorResponse(UniversalBaseModel):
    """
    Error response containing error info
    """

    developer_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="developerMessage"),
        pydantic.Field(alias="developerMessage", description="~"),
    ] = None
    """
    ~
    """

    help_link: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="helpLink"), pydantic.Field(alias="helpLink", description="~")
    ] = None
    """
    ~
    """

    http_status_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="httpStatusCode"),
        pydantic.Field(alias="httpStatusCode", description="~"),
    ] = None
    """
    ~
    """

    internal_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="internalCode"), pydantic.Field(alias="internalCode", description="~")
    ] = None
    """
    ~
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
