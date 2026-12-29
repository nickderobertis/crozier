

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .server_detail import ServerDetail
from .server_response_meta import ServerResponseMeta


class ServerResponse(UniversalBaseModel):
    """
    API response format with separated server data and registry metadata
    """

    server: ServerDetail
    meta: typing_extensions.Annotated[
        typing.Optional[ServerResponseMeta],
        FieldMetadata(alias="_meta"),
        pydantic.Field(alias="_meta", description="Registry-managed metadata"),
    ] = None
    """
    Registry-managed metadata
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
