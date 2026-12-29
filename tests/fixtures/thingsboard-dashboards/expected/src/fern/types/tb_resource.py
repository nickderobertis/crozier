

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_node import JsonNode
from .tb_resource_id import TbResourceId
from .tb_resource_resource_sub_type import TbResourceResourceSubType
from .tb_resource_resource_type import TbResourceResourceType
from .tenant_id import TenantId


class TbResource(UniversalBaseModel):
    """
    A JSON value representing the Resource.
    """

    id: typing.Optional[TbResourceId] = pydantic.Field(default=None)
    """
    JSON object with the Resource Id. Specify this field to update the Resource. Referencing non-existing Resource Id will cause error. Omit this field to create new Resource.
    """

    created_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdTime"),
        pydantic.Field(alias="createdTime", description="Timestamp of the resource creation, in milliseconds"),
    ] = None
    """
    Timestamp of the resource creation, in milliseconds
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[TenantId],
        FieldMetadata(alias="tenantId"),
        pydantic.Field(
            alias="tenantId", description="JSON object with Tenant Id. Tenant Id of the resource can't be changed."
        ),
    ] = None
    """
    JSON object with Tenant Id. Tenant Id of the resource can't be changed.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource title.
    """

    resource_type: typing_extensions.Annotated[
        typing.Optional[TbResourceResourceType],
        FieldMetadata(alias="resourceType"),
        pydantic.Field(alias="resourceType", description="Resource type."),
    ] = None
    """
    Resource type.
    """

    resource_sub_type: typing_extensions.Annotated[
        typing.Optional[TbResourceResourceSubType],
        FieldMetadata(alias="resourceSubType"),
        pydantic.Field(alias="resourceSubType", description="Resource sub type."),
    ] = None
    """
    Resource sub type.
    """

    resource_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resourceKey"),
        pydantic.Field(alias="resourceKey", description="Resource key."),
    ] = None
    """
    Resource key.
    """

    public_resource_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicResourceKey"), pydantic.Field(alias="publicResourceKey")
    ] = None
    etag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource etag.
    """

    file_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileName"),
        pydantic.Field(alias="fileName", description="Resource file name."),
    ] = None
    """
    Resource file name.
    """

    descriptor: typing.Optional[JsonNode] = None
    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource data.
    """

    preview: typing.Optional[str] = None
    name: typing.Optional[str] = None
    public: typing.Optional[bool] = None
    link: typing.Optional[str] = None
    public_link: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicLink"), pydantic.Field(alias="publicLink")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
