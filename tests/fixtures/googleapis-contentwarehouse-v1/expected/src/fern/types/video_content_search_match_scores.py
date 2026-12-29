

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_text_match_info import VideoContentSearchTextMatchInfo


class VideoContentSearchMatchScores(UniversalBaseModel):
    match_info: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchTextMatchInfo]],
        FieldMetadata(alias="matchInfo"),
        pydantic.Field(alias="matchInfo"),
    ] = None
    method: typing.Optional[str] = pydantic.Field(default=None)
    """
    The method used for matching, e.g. 'babel', 'nlp', 'neon', ßß'phonetic'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
