

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_coscam_conjunction import ResearchScamCoscamConjunction
from .research_scam_coscam_disjunction import ResearchScamCoscamDisjunction


class ResearchScamCoscamRestrictDefinition(UniversalBaseModel):
    """
    ////////////////////////////////////////////////////////////////////////////// RestrictDefinition: the set of conjunctions and disjunctions that define a single OR-of-ANDs-of-ORs restrict definition.
    """

    conjunctions: typing.Optional[typing.List[ResearchScamCoscamConjunction]] = pydantic.Field(default=None)
    """
    conjunctions - each conjunction is an AND-of-ORs; if any of these conjunctions match, then the entire restrict matches.
    """

    disjunctions: typing.Optional[typing.List[ResearchScamCoscamDisjunction]] = pydantic.Field(default=None)
    """
    disjunctions - each disjunction is an OR clause.
    """

    subs_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subsKey"),
        pydantic.Field(alias="subsKey", description="subs_key - ignore. Only used for testing."),
    ] = None
    """
    subs_key - ignore. Only used for testing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
