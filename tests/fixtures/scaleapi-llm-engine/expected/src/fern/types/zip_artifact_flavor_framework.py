

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ZipArtifactFlavorFramework_CustomBaseImage(UniversalBaseModel):
    framework_type: typing.Literal["custom_base_image"] = "custom_base_image"
    image_repository: str
    image_tag: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ZipArtifactFlavorFramework_Pytorch(UniversalBaseModel):
    framework_type: typing.Literal["pytorch"] = "pytorch"
    pytorch_image_tag: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ZipArtifactFlavorFramework_Tensorflow(UniversalBaseModel):
    framework_type: typing.Literal["tensorflow"] = "tensorflow"
    tensorflow_version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ZipArtifactFlavorFramework = typing_extensions.Annotated[
    typing.Union[
        ZipArtifactFlavorFramework_CustomBaseImage,
        ZipArtifactFlavorFramework_Pytorch,
        ZipArtifactFlavorFramework_Tensorflow,
    ],
    pydantic.Field(discriminator="framework_type"),
]
