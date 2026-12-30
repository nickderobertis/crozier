

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssistantApiCoreTypesGovernedColor(UniversalBaseModel):
    """
    LINT.IfChange Represents a color in the RGBA color space. This message mirrors google.type.Color. IMPORTANT: The definition of Color proto is being moved to //assistant/api/core_types/color_type.proto. All existing references will be updated to point to the new location. If you are adding a reference, use the new one instead.
    """

    alpha: typing.Optional[float] = pydantic.Field(default=None)
    """
    The fraction of this color that should be applied to the pixel. That is, the final pixel color is defined by the equation: pixel color = alpha * (this color) + (1.0 - alpha) * (background color) This means that a value of 1.0 corresponds to a solid color, whereas a value of 0.0 corresponds to a completely transparent color. If omitted, this color object is to be rendered as a solid color (as if the alpha value had been explicitly given with a value of 1.0).
    """

    blue: typing.Optional[float] = pydantic.Field(default=None)
    """
    The amount of blue in the color as a value in the interval [0, 1].
    """

    green: typing.Optional[float] = pydantic.Field(default=None)
    """
    The amount of green in the color as a value in the interval [0, 1].
    """

    red: typing.Optional[float] = pydantic.Field(default=None)
    """
    The amount of red in the color as a value in the interval [0, 1].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
