

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_contact_mutation_context import SocialGraphApiProtoContactMutationContext


class SocialGraphApiProtoContactCreateContext(UniversalBaseModel):
    """
    The ContactEditContext message is a wrapper around the generic ContactMutationContext data to represent when and where a contact create was performed.
    """

    mutation_context: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoContactMutationContext],
        FieldMetadata(alias="mutationContext"),
        pydantic.Field(alias="mutationContext"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
