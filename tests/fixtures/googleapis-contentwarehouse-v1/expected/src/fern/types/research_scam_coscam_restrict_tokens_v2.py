

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_coscam_token_group import ResearchScamCoscamTokenGroup


class ResearchScamCoscamRestrictTokensV2(UniversalBaseModel):
    """
    ////////////////////////////////////////////////////////////////////////////// RestrictTokensV2: a set of group:token tuples, collated by group.
    """

    token_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScamCoscamTokenGroup]],
        FieldMetadata(alias="tokenGroups"),
        pydantic.Field(alias="tokenGroups", description="token_groups - group:token tuples, collated by group."),
    ] = None
    """
    token_groups - group:token tuples, collated by group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
