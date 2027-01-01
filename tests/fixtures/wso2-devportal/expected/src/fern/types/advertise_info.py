

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .advertise_info_vendor import AdvertiseInfoVendor


class AdvertiseInfo(UniversalBaseModel):
    advertised: typing.Optional[bool] = None
    api_external_production_endpoint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiExternalProductionEndpoint"),
        pydantic.Field(alias="apiExternalProductionEndpoint"),
    ] = None
    api_external_sandbox_endpoint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiExternalSandboxEndpoint"),
        pydantic.Field(alias="apiExternalSandboxEndpoint"),
    ] = None
    original_dev_portal_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalDevPortalUrl"), pydantic.Field(alias="originalDevPortalUrl")
    ] = None
    api_owner: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiOwner"), pydantic.Field(alias="apiOwner")
    ] = None
    vendor: typing.Optional[AdvertiseInfoVendor] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
