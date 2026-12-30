

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoTimedtextS4LangScore(UniversalBaseModel):
    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score between 0.0 and 1.0; the relative probability that this is the language of the video. This should not be interpreted as an absolute probability. For instance, scores may be calculated for all languages even for videos for which no speech was detected.
    """

    lang_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="langCode"),
        pydantic.Field(
            alias="langCode",
            description="The language code for one of the languages supported by automatic language identification.",
        ),
    ] = None
    """
    The language code for one of the languages supported by automatic language identification.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
