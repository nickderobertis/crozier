

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_document_per_category_list import EnterpriseTopazSidekickDocumentPerCategoryList
from .enterprise_topaz_sidekick_get_and_keep_ahead_card_proto_declined_events import (
    EnterpriseTopazSidekickGetAndKeepAheadCardProtoDeclinedEvents,
)


class EnterpriseTopazSidekickGetAndKeepAheadCardProto(UniversalBaseModel):
    """
    Get and keep ahead card
    """

    declined_events: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickGetAndKeepAheadCardProtoDeclinedEvents],
        FieldMetadata(alias="declinedEvents"),
        pydantic.Field(alias="declinedEvents"),
    ] = None
    mentioned_documents: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickDocumentPerCategoryList],
        FieldMetadata(alias="mentionedDocuments"),
        pydantic.Field(alias="mentionedDocuments"),
    ] = None
    shared_documents: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickDocumentPerCategoryList],
        FieldMetadata(alias="sharedDocuments"),
        pydantic.Field(alias="sharedDocuments"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickGetAndKeepAheadCardProto)
