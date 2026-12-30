

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .research_scam_coscam_easy_conjunction import ResearchScamCoscamEasyConjunction


class ResearchScamCoscamEasyRestrictDefinition(UniversalBaseModel):
    """
    Each EasyRestrictDefinition represents an OR-of-ANDs-of-ORs block.
    """

    conjunctions: typing.Optional[typing.List[ResearchScamCoscamEasyConjunction]] = pydantic.Field(default=None)
    """
    conjunctions is the set of AND-of-ORs blocks.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
