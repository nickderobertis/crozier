

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .instant import Instant
from .presigned_put_url_response_url import PresignedPutUrlResponseUrl
from .rescale_region import RescaleRegion


class PresignedPutUrlResponse(UniversalBaseModel):
    url: typing.Optional[PresignedPutUrlResponseUrl] = None
    storage_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storageName"), pydantic.Field(alias="storageName")
    ] = None
    region: typing.Optional[RescaleRegion] = None
    expiration: typing.Optional[Instant] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
