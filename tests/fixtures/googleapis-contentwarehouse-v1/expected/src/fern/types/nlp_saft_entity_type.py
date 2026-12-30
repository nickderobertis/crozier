

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_entity_type_domain import NlpSaftEntityTypeDomain
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftEntityType(UniversalBaseModel):
    """
    A generic type description for an entity.
    """

    based_on_mention: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="basedOnMention"),
        pydantic.Field(
            alias="basedOnMention",
            description="This field can be used to specify if the entity type has been annotated or predicted from a specific mention of the entity. However, the entity type does still apply to the entity as a whole, and not just a specific mention.",
        ),
    ] = None
    """
    This field can be used to specify if the entity type has been annotated or predicted from a specific mention of the entity. However, the entity type does still apply to the entity as a whole, and not just a specific mention.
    """

    domain: typing.Optional[NlpSaftEntityTypeDomain] = pydantic.Field(default=None)
    """
    A domain name for the set that this particular type belongs to.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this entity type.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type name, like "/saft/person". See README.entity-types for the inventory of SAFT type tags.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score for this type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
