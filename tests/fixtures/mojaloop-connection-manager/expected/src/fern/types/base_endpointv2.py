

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .base_endpointv2direction import BaseEndpointv2Direction
from .base_endpointv2state import BaseEndpointv2State


class BaseEndpointv2(UniversalBaseModel):
    """
    Common properties to both for Endpoint Ingress & Egress configurations
    """

    id: typing.Optional[int] = None
    direction: typing.Optional[BaseEndpointv2Direction] = None
    state: typing.Optional[BaseEndpointv2State] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    dfsp_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dfspId"), pydantic.Field(alias="dfspId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
