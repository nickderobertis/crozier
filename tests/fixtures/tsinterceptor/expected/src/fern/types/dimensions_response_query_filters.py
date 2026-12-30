

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DimensionsResponseQueryFilters(UniversalBaseModel):
    server_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverName"), pydantic.Field(alias="serverName")
    ] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId")
    ] = None
    method: typing.Optional[str] = None
    source_ip: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceIP"), pydantic.Field(alias="sourceIP")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
