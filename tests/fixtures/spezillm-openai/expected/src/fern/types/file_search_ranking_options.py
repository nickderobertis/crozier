

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_search_ranking_options_ranker import FileSearchRankingOptionsRanker


class FileSearchRankingOptions(UniversalBaseModel):
    """
    The ranking options for the file search. If not specified, the file search tool will use the `auto` ranker and a score_threshold of 0.

    See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.
    """

    ranker: typing.Optional[FileSearchRankingOptionsRanker] = pydantic.Field(default=None)
    """
    The ranker to use for the file search. If not specified will use the `auto` ranker.
    """

    score_threshold: float = pydantic.Field()
    """
    The score threshold for the file search. All values must be a floating point number between 0 and 1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
