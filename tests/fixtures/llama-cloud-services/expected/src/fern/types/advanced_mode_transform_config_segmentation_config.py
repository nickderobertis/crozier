

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AdvancedModeTransformConfigSegmentationConfig_None(UniversalBaseModel):
    """
    Configuration for the segmentation.
    """

    mode: typing.Literal["none"] = "none"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AdvancedModeTransformConfigSegmentationConfig_Page(UniversalBaseModel):
    """
    Configuration for the segmentation.
    """

    mode: typing.Literal["page"] = "page"
    page_separator: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AdvancedModeTransformConfigSegmentationConfig_Element(UniversalBaseModel):
    """
    Configuration for the segmentation.
    """

    mode: typing.Literal["element"] = "element"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AdvancedModeTransformConfigSegmentationConfig = typing_extensions.Annotated[
    typing.Union[
        AdvancedModeTransformConfigSegmentationConfig_None,
        AdvancedModeTransformConfigSegmentationConfig_Page,
        AdvancedModeTransformConfigSegmentationConfig_Element,
    ],
    pydantic.Field(discriminator="mode"),
]
