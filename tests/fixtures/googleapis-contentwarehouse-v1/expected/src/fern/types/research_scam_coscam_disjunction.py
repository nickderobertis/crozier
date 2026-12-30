

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_coscam_token_group import ResearchScamCoscamTokenGroup


class ResearchScamCoscamDisjunction(UniversalBaseModel):
    """
    ////////////////////////////////////////////////////////////////////////////// Disjunction: a single OR clause that contains multiple group:token tuples.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    key - a uint64 key that uniquely identifies this disjunction.
    """

    token_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScamCoscamTokenGroup]],
        FieldMetadata(alias="tokenGroups"),
        pydantic.Field(
            alias="tokenGroups",
            description="groups - the group:token tuples that make up this disjunction. The disjunction will be active if *any* off the group:token tuples are present in a request.",
        ),
    ] = None
    """
    groups - the group:token tuples that make up this disjunction. The disjunction will be active if *any* off the group:token tuples are present in a request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
