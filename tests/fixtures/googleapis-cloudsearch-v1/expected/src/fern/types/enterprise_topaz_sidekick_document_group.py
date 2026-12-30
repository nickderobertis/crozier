

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_common_document import EnterpriseTopazSidekickCommonDocument
from .enterprise_topaz_sidekick_document_group_group_type import EnterpriseTopazSidekickDocumentGroupGroupType


class EnterpriseTopazSidekickDocumentGroup(UniversalBaseModel):
    """
    Represents a mapping between a document type and its corresponding documents. Use for Work in Progress card in v1 homepage.
    """

    group_type: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickDocumentGroupGroupType],
        FieldMetadata(alias="groupType"),
        pydantic.Field(alias="groupType", description="Document group type"),
    ] = None
    """
    Document group type
    """

    personalized_document: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickCommonDocument]],
        FieldMetadata(alias="personalizedDocument"),
        pydantic.Field(alias="personalizedDocument", description="The list of corresponding documents."),
    ] = None
    """
    The list of corresponding documents.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickDocumentGroup)
