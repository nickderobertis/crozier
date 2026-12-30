

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .extra_snippet_info_response_match_info import ExtraSnippetInfoResponseMatchInfo
from .extra_snippet_info_response_query_subitem import ExtraSnippetInfoResponseQuerySubitem
from .extra_snippet_info_response_tidbit import ExtraSnippetInfoResponseTidbit


class ExtraSnippetInfoResponse(UniversalBaseModel):
    """
    the extra info response from ascorer used to build snippets in GWS experiments
    """

    matchinfo: typing.Optional[ExtraSnippetInfoResponseMatchInfo] = None
    querysubitem: typing.Optional[typing.List[ExtraSnippetInfoResponseQuerySubitem]] = None
    tidbit: typing.Optional[typing.List[ExtraSnippetInfoResponseTidbit]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
