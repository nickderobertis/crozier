

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .enterprise_topaz_sidekick_common_document import EnterpriseTopazSidekickCommonDocument
from .enterprise_topaz_sidekick_document_per_category_list_document_per_category_list_entry_category import (
    EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory,
)


class EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntry(UniversalBaseModel):
    category: typing.Optional[EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntryCategory] = None
    document: typing.Optional[EnterpriseTopazSidekickCommonDocument] = None
    rationale: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reason this document was selected.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntry)
