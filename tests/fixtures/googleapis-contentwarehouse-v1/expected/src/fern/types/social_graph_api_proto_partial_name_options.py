

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_partial_name_options_parsed_display_name_spec import (
    SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpec,
)
from .social_graph_api_proto_partial_name_options_two_part_name_spec import (
    SocialGraphApiProtoPartialNameOptionsTwoPartNameSpec,
)


class SocialGraphApiProtoPartialNameOptions(UniversalBaseModel):
    """
    For general information about Limited Profiles, see go/limited-profiles-api. LINT.IfChange
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    IETF BCP-47 language code that should be used for localizing the name computation (go/bcp-47). If not provided, we'll use the name origin detector to infer it. If unable to detect, "en" will be assumed.
    """

    parsed_display_name_spec: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpec],
        FieldMetadata(alias="parsedDisplayNameSpec"),
        pydantic.Field(alias="parsedDisplayNameSpec"),
    ] = None
    two_part_name_spec: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPartialNameOptionsTwoPartNameSpec],
        FieldMetadata(alias="twoPartNameSpec"),
        pydantic.Field(alias="twoPartNameSpec"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
