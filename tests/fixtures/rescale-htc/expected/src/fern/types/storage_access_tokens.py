

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rescale_region import RescaleRegion
from .storage_access_token import StorageAccessToken


class StorageAccessTokens(UniversalBaseModel):
    default_region: typing_extensions.Annotated[
        typing.Optional[RescaleRegion], FieldMetadata(alias="defaultRegion"), pydantic.Field(alias="defaultRegion")
    ] = None
    region_stores: typing_extensions.Annotated[
        typing.Optional[typing.List[StorageAccessToken]],
        FieldMetadata(alias="regionStores"),
        pydantic.Field(alias="regionStores"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
