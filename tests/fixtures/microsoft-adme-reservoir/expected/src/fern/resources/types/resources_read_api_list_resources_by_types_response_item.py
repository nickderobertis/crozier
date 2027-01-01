

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .resources_read_api_list_resources_by_types_response_item_active_status import (
    ResourcesReadApiListResourcesByTypesResponseItemActiveStatus,
)


class ResourcesReadApiListResourcesByTypesResponseItem(UniversalBaseModel):
    active_status: typing_extensions.Annotated[
        typing.Optional[ResourcesReadApiListResourcesByTypesResponseItemActiveStatus],
        FieldMetadata(alias="activeStatus"),
        pydantic.Field(alias="activeStatus", description="Indicates if resource is active"),
    ] = None
    """
    Indicates if resource is active
    """

    alternate_uris: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="alternateUris"),
        pydantic.Field(alias="alternateUris", description="Alternate uris of the resource"),
    ]
    """
    Alternate uris of the resource
    """

    custom_data: typing_extensions.Annotated[
        typing.Dict[str, str],
        FieldMetadata(alias="customData"),
        pydantic.Field(alias="customData", description="Extra meta data associated to resource"),
    ]
    """
    Extra meta data associated to resource
    """

    last_changed: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="lastChanged"),
        pydantic.Field(alias="lastChanged", description="Date of last modification"),
    ]
    """
    Date of last modification
    """

    name: str = pydantic.Field()
    """
    Resource title
    """

    source_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sourceCount"),
        pydantic.Field(alias="sourceCount", description="Number of objects referencing the resource"),
    ] = None
    """
    Number of objects referencing the resource
    """

    store_created: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="storeCreated"),
        pydantic.Field(alias="storeCreated", description="Date of first entry in data store"),
    ]
    """
    Date of first entry in data store
    """

    store_last_write: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="storeLastWrite"),
        pydantic.Field(alias="storeLastWrite", description="Date of last entry in data store"),
    ]
    """
    Date of last entry in data store
    """

    target_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="targetCount"),
        pydantic.Field(alias="targetCount", description="Number of objects referenced by the resource"),
    ] = None
    """
    Number of objects referenced by the resource
    """

    uri: str = pydantic.Field()
    """
    Unique Resource Identifier of the resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
