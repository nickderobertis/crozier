

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .base_endpoint_direction import BaseEndpointDirection
from .base_endpoint_state import BaseEndpointState
from .base_endpoint_type import BaseEndpointType


class BaseEndpoint(UniversalBaseModel):
    """
    Common properties to both IP and URL endpoints
    """

    id: typing.Optional[int] = None
    type: typing.Optional[BaseEndpointType] = None
    direction: typing.Optional[BaseEndpointDirection] = None
    state: typing.Optional[BaseEndpointState] = None
    created_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdDate"), pydantic.Field(alias="createdDate")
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
