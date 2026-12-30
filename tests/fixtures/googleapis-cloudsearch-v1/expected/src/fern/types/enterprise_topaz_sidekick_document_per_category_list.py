

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_document_per_category_list_document_per_category_list_entry import (
    EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntry,
)
from .enterprise_topaz_sidekick_document_per_category_list_list_type import (
    EnterpriseTopazSidekickDocumentPerCategoryListListType,
)


class EnterpriseTopazSidekickDocumentPerCategoryList(UniversalBaseModel):
    documents: typing.Optional[
        typing.List[EnterpriseTopazSidekickDocumentPerCategoryListDocumentPerCategoryListEntry]
    ] = None
    help_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="helpMessage"),
        pydantic.Field(
            alias="helpMessage",
            description="Localized message explaining how the documents were derived (e.g. from the last 30 days activity). This field is optional.",
        ),
    ] = None
    """
    Localized message explaining how the documents were derived (e.g. from the last 30 days activity). This field is optional.
    """

    list_type: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickDocumentPerCategoryListListType],
        FieldMetadata(alias="listType"),
        pydantic.Field(alias="listType"),
    ] = None
    list_type_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="listTypeDescription"),
        pydantic.Field(
            alias="listTypeDescription", description="Description of the types of documents present in the list."
        ),
    ] = None
    """
    Description of the types of documents present in the list.
    """

    response_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="responseMessage"),
        pydantic.Field(
            alias="responseMessage", description="Response message in case no documents are present in the card."
        ),
    ] = None
    """
    Response message in case no documents are present in the card.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickDocumentPerCategoryList)
