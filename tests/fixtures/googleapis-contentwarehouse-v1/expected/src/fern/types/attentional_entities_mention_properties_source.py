

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .attentional_entities_mention_properties_source_client import AttentionalEntitiesMentionPropertiesSourceClient
from .attentional_entities_mention_properties_source_system import AttentionalEntitiesMentionPropertiesSourceSystem
from .attentional_entities_mention_properties_source_user import AttentionalEntitiesMentionPropertiesSourceUser


class AttentionalEntitiesMentionPropertiesSource(UniversalBaseModel):
    """
    The agent or system from which the mention was derived. Each mention corresponds to a single source.
    """

    client: typing.Optional[AttentionalEntitiesMentionPropertiesSourceClient] = None
    system: typing.Optional[AttentionalEntitiesMentionPropertiesSourceSystem] = None
    user: typing.Optional[AttentionalEntitiesMentionPropertiesSourceUser] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
