

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ODataErrorsInnerError(UniversalBaseModel):
    date: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Date when the error occured
    """

    client_request_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="client-request-id"),
        pydantic.Field(alias="client-request-id", description="Client request Id as sent by the client application"),
    ] = None
    """
    Client request Id as sent by the client application
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    request_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="request-id"),
        pydantic.Field(alias="request-id", description="Request Id as tracked internally by the service"),
    ] = None
    """
    Request Id as tracked internally by the service
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
