

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .background_colored_text_background_color import BackgroundColoredTextBackgroundColor


class BackgroundColoredText(UniversalBaseModel):
    background_color: typing_extensions.Annotated[
        typing.Optional[BackgroundColoredTextBackgroundColor],
        FieldMetadata(alias="backgroundColor"),
        pydantic.Field(
            alias="backgroundColor",
            description="[Optional] Color of the background. The text color can change depending on the selected background color, and the client does not have control over this. If missing, the background will be WHITE.",
        ),
    ] = None
    """
    [Optional] Color of the background. The text color can change depending on the selected background color, and the client does not have control over this. If missing, the background will be WHITE.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    [Required] The text to display.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
