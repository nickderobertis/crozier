

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .table_metadata_context_message_role import TableMetadataContextMessageRole


class TableMetadataContextMessage(UniversalBaseModel):
    """
    One visible chat turn supplied to the table-metadata specialist.
    """

    role: TableMetadataContextMessageRole
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
