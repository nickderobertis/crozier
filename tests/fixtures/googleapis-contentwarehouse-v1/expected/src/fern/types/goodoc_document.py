

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .goodoc_document_header import GoodocDocumentHeader
from .goodoc_document_page import GoodocDocumentPage


class GoodocDocument(UniversalBaseModel):
    """
    Top-level representation of OCRed document
    """

    editing_history: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="EditingHistory"),
        pydantic.Field(
            alias="EditingHistory",
            description='Debug info, recording the history of any editing done through the interface in goodoc-editing.h. The strings look like "MoveParagraph(page_index = 0, source_block_index = 3, ...);',
        ),
    ] = None
    """
    Debug info, recording the history of any editing done through the interface in goodoc-editing.h. The strings look like "MoveParagraph(page_index = 0, source_block_index = 3, ...);
    """

    logical_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="LogicalEntity"),
        pydantic.Field(
            alias="LogicalEntity",
            description="Logical entities are stored as blobs. Depending on the kind of thing this is a goodoc of, a separate .proto file is expected to define the logical entity structure. Hence we can still parse this as a goodoc for people who dont care about this, and people who care about this can parse it specifically. ocr/goodoc/logical-entity-utils.h has methods to read and write these. See Goodoc++ doc",
        ),
    ] = None
    """
    Logical entities are stored as blobs. Depending on the kind of thing this is a goodoc of, a separate .proto file is expected to define the logical entity structure. Hence we can still parse this as a goodoc for people who dont care about this, and people who care about this can parse it specifically. ocr/goodoc/logical-entity-utils.h has methods to read and write these. See Goodoc++ doc
    """

    logical_entity_message_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="LogicalEntityMessageName"),
        pydantic.Field(
            alias="LogicalEntityMessageName",
            description="The names of the proto messages serialized in LogicalEntity, one for each LogicalEntity. The repetitions should number 0 to leave this unspecified, or they should equal the number of LogicalEntity strings.",
        ),
    ] = None
    """
    The names of the proto messages serialized in LogicalEntity, one for each LogicalEntity. The repetitions should number 0 to leave this unspecified, or they should equal the number of LogicalEntity strings.
    """

    sub_documents: typing_extensions.Annotated[
        typing.Optional[typing.List["GoodocDocument"]],
        FieldMetadata(alias="SubDocuments"),
        pydantic.Field(alias="SubDocuments", description="For multi-goodoc documents"),
    ] = None
    """
    For multi-goodoc documents
    """

    header: typing.Optional[GoodocDocumentHeader] = None
    page: typing.Optional[typing.List[GoodocDocumentPage]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoodocDocument)
