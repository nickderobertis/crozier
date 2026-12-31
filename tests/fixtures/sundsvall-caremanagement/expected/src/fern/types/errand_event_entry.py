

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ErrandEventEntry(UniversalBaseModel):
    id: typing.Optional[str] = None
    errand_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="errandId"), pydantic.Field(alias="errandId")
    ] = None
    municipality_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="municipalityId"), pydantic.Field(alias="municipalityId")
    ] = None
    namespace: typing.Optional[str] = None
    source: typing.Optional[str] = None
    action: typing.Optional[str] = None
    target: typing.Optional[str] = None
    description: typing.Optional[str] = None
    http_method: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="httpMethod"), pydantic.Field(alias="httpMethod")
    ] = None
    request_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="requestPath"), pydantic.Field(alias="requestPath")
    ] = None
    actor: typing.Optional[str] = None
    actor_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="actorType"), pydantic.Field(alias="actorType")
    ] = None
    request_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="requestId"), pydantic.Field(alias="requestId")
    ] = None
    status_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="statusCode"), pydantic.Field(alias="statusCode")
    ] = None
    created: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
