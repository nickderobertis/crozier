

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2namespaces_namespace_syncs_response_data_item_status import (
    GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus,
)


class GetApiV2NamespacesNamespaceSyncsResponseDataItem(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    a unique uuid string that identifies a namespace mirroring sync process
    """

    status: typing.Optional[GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus] = pydantic.Field(default=None)
    """
    string that indicate the status of the sync process
    """

    ended_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endedAt"),
        pydantic.Field(alias="endedAt", description="timestamp of process completion"),
    ] = None
    """
    timestamp of process completion
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="timestamp of creation date"),
    ] = None
    """
    timestamp of creation date
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="timestamp of last updating date"),
    ] = None
    """
    timestamp of last updating date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
