

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageMonetizationFeaturedImageProperties(UniversalBaseModel):
    inspiration_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="inspirationScore"),
        pydantic.Field(alias="inspirationScore", description="How an image is inspirational, [0, 1]."),
    ] = None
    """
    How an image is inspirational, [0, 1].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
