

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudDocumentaiV1DocumentStyleFontSize(UniversalBaseModel):
    """
    Font size with unit.
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    Font size for the text.
    """

    unit: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unit for the font size. Follows CSS naming (such as `in`, `px`, and `pt`).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
