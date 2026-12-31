

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EdgeResourceHttpInterfaceEndpointsItem(UniversalBaseModel):
    name: typing.Optional[float] = None
    description: typing.Optional[float] = None
    method: typing.Optional[str] = None
    url: typing.Optional[str] = None
    request_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="requestType"), pydantic.Field(alias="requestType")
    ] = None
    response_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="responseType"), pydantic.Field(alias="responseType")
    ] = None
    request_payload_example: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="requestPayloadExample"),
        pydantic.Field(alias="requestPayloadExample"),
    ] = None
    response_payload_example: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="responsePayloadExample"),
        pydantic.Field(alias="responsePayloadExample"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
