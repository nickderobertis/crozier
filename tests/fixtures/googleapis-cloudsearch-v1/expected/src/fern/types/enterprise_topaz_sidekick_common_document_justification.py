

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .enterprise_topaz_sidekick_common_document_justification_reason import (
    EnterpriseTopazSidekickCommonDocumentJustificationReason,
)


class EnterpriseTopazSidekickCommonDocumentJustification(UniversalBaseModel):
    """
    Justification of why we are reporting the document.
    """

    justification: typing.Optional[str] = pydantic.Field(default=None)
    """
    A locale aware message that explains why this document was selected.
    """

    reason: typing.Optional[EnterpriseTopazSidekickCommonDocumentJustificationReason] = pydantic.Field(default=None)
    """
    Reason on why the document is selected. Populate for trending documents.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
