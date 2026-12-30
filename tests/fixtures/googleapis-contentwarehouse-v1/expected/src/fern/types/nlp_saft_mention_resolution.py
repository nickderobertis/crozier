

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_entity_profile import NlpSaftEntityProfile
from .nlp_saft_mention_resolution_type import NlpSaftMentionResolutionType


class NlpSaftMentionResolution(UniversalBaseModel):
    """
    Mention resolution for encoding the concept id (e.g. mid) for a mention.
    """

    profile: typing.Optional[NlpSaftEntityProfile] = pydantic.Field(default=None)
    """
    Profile for mention information.
    """

    type: typing.Optional[NlpSaftMentionResolutionType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
