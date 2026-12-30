

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_config_generated_fullsize_image_dto import AdminConfigGeneratedFullsizeImageDto
from .admin_config_generated_image_dto import AdminConfigGeneratedImageDto
from .colorspace import Colorspace


class AdminConfigImageDto(UniversalBaseModel):
    colorspace: Colorspace
    extract_embedded: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="extractEmbedded"),
        pydantic.Field(alias="extractEmbedded", description="Extract embedded"),
    ]
    """
    Extract embedded
    """

    fullsize: AdminConfigGeneratedFullsizeImageDto
    preview: AdminConfigGeneratedImageDto
    thumbnail: AdminConfigGeneratedImageDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
