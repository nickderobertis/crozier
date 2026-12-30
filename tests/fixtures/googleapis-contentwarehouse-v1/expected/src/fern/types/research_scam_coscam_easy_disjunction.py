

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_coscam_token_group import ResearchScamCoscamTokenGroup


class ResearchScamCoscamEasyDisjunction(UniversalBaseModel):
    """
    Each EasyDisjunction represents one OR clause.
    """

    is_positive: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPositive"),
        pydantic.Field(
            alias="isPositive",
            description="If is_positive is set to false, then the entire disjunction is negated, and will be true only if none of its members is true.",
        ),
    ] = None
    """
    If is_positive is set to false, then the entire disjunction is negated, and will be true only if none of its members is true.
    """

    token_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScamCoscamTokenGroup]],
        FieldMetadata(alias="tokenGroups"),
        pydantic.Field(
            alias="tokenGroups",
            description="token_groups - the group:token tuples that make up this disjunction. The disjunction will be active if *any* off the group:token tuples are present in a request.",
        ),
    ] = None
    """
    token_groups - the group:token tuples that make up this disjunction. The disjunction will be active if *any* off the group:token tuples are present in a request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
