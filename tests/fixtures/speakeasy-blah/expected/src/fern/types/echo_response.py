

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_parameter import QueryParameter


class EchoResponse(UniversalBaseModel):
    """
    Raw http Request info
    """

    body: typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]] = None
    headers: typing.Optional[typing.Dict[str, str]] = None
    method: typing.Optional[str] = None
    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    relativePath
    """

    query: typing.Optional[typing.Dict[str, QueryParameter]] = None
    upload_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="uploadCount"), pydantic.Field(alias="uploadCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
