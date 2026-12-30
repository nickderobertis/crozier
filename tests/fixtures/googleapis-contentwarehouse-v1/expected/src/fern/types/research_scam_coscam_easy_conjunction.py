

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .research_scam_coscam_easy_disjunction import ResearchScamCoscamEasyDisjunction


class ResearchScamCoscamEasyConjunction(UniversalBaseModel):
    """
    Each EasyConjunction represents an AND-of-ORs block.
    """

    disjunctions: typing.Optional[typing.List[ResearchScamCoscamEasyDisjunction]] = pydantic.Field(default=None)
    """
    disjunctions is the set of OR clauses that
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
