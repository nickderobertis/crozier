

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_partial_name_options_name_part_spec import (
    SocialGraphApiProtoPartialNameOptionsNamePartSpec,
)


class SocialGraphApiProtoPartialNameOptionsTwoPartNameSpec(UniversalBaseModel):
    """
    Holds the name specs for the two parts of a name, as they are structured in storage (given and family).
    """

    family_name_spec: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPartialNameOptionsNamePartSpec],
        FieldMetadata(alias="familyNameSpec"),
        pydantic.Field(alias="familyNameSpec"),
    ] = None
    given_name_spec: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPartialNameOptionsNamePartSpec],
        FieldMetadata(alias="givenNameSpec"),
        pydantic.Field(alias="givenNameSpec"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
