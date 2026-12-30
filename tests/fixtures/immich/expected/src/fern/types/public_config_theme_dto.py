

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PublicConfigThemeDto(UniversalBaseModel):
    custom_css: typing_extensions.Annotated[
        str, FieldMetadata(alias="customCss"), pydantic.Field(alias="customCss", description="Custom CSS for theming")
    ]
    """
    Custom CSS for theming
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
