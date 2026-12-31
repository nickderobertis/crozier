

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_endpoint_ur_ls_item_default_version_ur_ls import ApiEndpointUrLsItemDefaultVersionUrLs
from .api_endpoint_ur_ls_item_ur_ls import ApiEndpointUrLsItemUrLs


class ApiEndpointUrLsItem(UniversalBaseModel):
    environment_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="environmentName"), pydantic.Field(alias="environmentName")
    ] = None
    environment_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="environmentDisplayName"),
        pydantic.Field(alias="environmentDisplayName"),
    ] = None
    environment_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="environmentType"), pydantic.Field(alias="environmentType")
    ] = None
    ur_ls: typing_extensions.Annotated[
        typing.Optional[ApiEndpointUrLsItemUrLs], FieldMetadata(alias="URLs"), pydantic.Field(alias="URLs")
    ] = None
    default_version_ur_ls: typing_extensions.Annotated[
        typing.Optional[ApiEndpointUrLsItemDefaultVersionUrLs],
        FieldMetadata(alias="defaultVersionURLs"),
        pydantic.Field(alias="defaultVersionURLs"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
