

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .universalsearch_new_packer_knowledge_result_support_provenance_entity_group_type import (
    UniversalsearchNewPackerKnowledgeResultSupportProvenanceEntityGroupType,
)


class UniversalsearchNewPackerKnowledgeResultSupportProvenance(UniversalBaseModel):
    """
    Information about provenance of a result support.
    """

    entity_group_type: typing_extensions.Annotated[
        typing.Optional[UniversalsearchNewPackerKnowledgeResultSupportProvenanceEntityGroupType],
        FieldMetadata(alias="entityGroupType"),
        pydantic.Field(
            alias="entityGroupType",
            description="Entity group type of the supported entity. This field should only be set for support on entities.",
        ),
    ] = None
    """
    Entity group type of the supported entity. This field should only be set for support on entities.
    """

    from_answer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fromAnswer"),
        pydantic.Field(
            alias="fromAnswer",
            description="===== Deprecated Fields ===== The bool flag indicating whether the ResultSupport comes from answer entities.",
        ),
    ] = None
    """
    ===== Deprecated Fields ===== The bool flag indicating whether the ResultSupport comes from answer entities.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The provenance provider name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
