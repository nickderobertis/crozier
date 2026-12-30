

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .social_graph_api_proto_search_profile_social_link_type import SocialGraphApiProtoSearchProfileSocialLinkType


class SocialGraphApiProtoSearchProfileSocialLink(UniversalBaseModel):
    """
    Wraps social profile information about the user.
    """

    link: typing.Optional[str] = None
    type: typing.Optional[SocialGraphApiProtoSearchProfileSocialLinkType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
