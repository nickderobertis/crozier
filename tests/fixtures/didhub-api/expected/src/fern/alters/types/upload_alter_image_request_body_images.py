

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .upload_alter_image_request_body_images_images_item import UploadAlterImageRequestBodyImagesImagesItem


class UploadAlterImageRequestBodyImages(UniversalBaseModel):
    """
    Multiple image upload (new format)
    """

    images: typing.List[UploadAlterImageRequestBodyImagesImagesItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
