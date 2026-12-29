

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_localized_string import RepositoryWebrefLocalizedString
from .repository_webref_name_debug_info_candidate_info import RepositoryWebrefNameDebugInfoCandidateInfo


class RepositoryWebrefNameDebugInfo(UniversalBaseModel):
    """
    Collects signals from one query used for prior learning.
    """

    candidates: typing.Optional[typing.List[RepositoryWebrefNameDebugInfoCandidateInfo]] = pydantic.Field(default=None)
    """
    List of per-candidate signals derived from annotation of this query.
    """

    query: typing.Optional[RepositoryWebrefLocalizedString] = pydantic.Field(default=None)
    """
    Query with region (language is set in parent NameInfo).
    """

    weight: typing.Optional[float] = pydantic.Field(default=None)
    """
    Query weight used in learning.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
