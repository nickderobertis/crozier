

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .social_graph_api_proto_display_name_source_source import SocialGraphApiProtoDisplayNameSourceSource


class SocialGraphApiProtoDisplayNameSource(UniversalBaseModel):
    source: typing.Optional[SocialGraphApiProtoDisplayNameSourceSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
