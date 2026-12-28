

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuthenticationServiceExceptionDto(UniversalBaseModel):
    status_code: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="statusCode"),
        pydantic.Field(alias="statusCode", description="Status code of the HTTP Request"),
    ]
    """
    Status code of the HTTP Request
    """

    code: str = pydantic.Field()
    """
    Code of the result
    """

    message: str = pydantic.Field()
    """
    Exception message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
