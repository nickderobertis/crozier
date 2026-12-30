

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .photos_hdr_metadata_gainmap import PhotosHdrMetadataGainmap


class PhotosHdrMetadata(UniversalBaseModel):
    """
    HDR Metadata describes in what way an image expresses high dynamic range information (e.g. using a gainmap or a specialized color space).
    """

    gainmap: typing.Optional[PhotosHdrMetadataGainmap] = pydantic.Field(default=None)
    """
    Indicates the presence of some kind of gainmap-utilizing format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
