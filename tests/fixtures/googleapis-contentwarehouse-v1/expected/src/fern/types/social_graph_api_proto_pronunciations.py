

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .social_graph_api_proto_pronunciation import SocialGraphApiProtoPronunciation


class SocialGraphApiProtoPronunciations(UniversalBaseModel):
    """
    Container proto for repeated pronunciation objects. For example, a set of pronunciations that can be added to a single name field.
    """

    pronunciation: typing.Optional[typing.List[SocialGraphApiProtoPronunciation]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
