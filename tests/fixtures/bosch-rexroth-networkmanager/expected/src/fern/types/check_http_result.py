

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CheckHttpResult(UniversalBaseModel):
    """
    The result of the http check
    """

    status_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="statusCode"),
        pydantic.Field(alias="statusCode", description="Http status code of check request"),
    ] = None
    """
    Http status code of check request
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Http status of check request
    """

    rtt: typing.Optional[int] = pydantic.Field(default=None)
    """
    Round trip time of check request in milliseconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
