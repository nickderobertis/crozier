

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GeostoreKnowledgeGraphReferenceProto(UniversalBaseModel):
    """
    The reference to an entity in the KnowledgeGraph. For details on the KnowledgeGraph see http://goto/kg.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    KG Identifier (MID). For details, see http://go/ke-bg-knowledge-graph#mids.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
