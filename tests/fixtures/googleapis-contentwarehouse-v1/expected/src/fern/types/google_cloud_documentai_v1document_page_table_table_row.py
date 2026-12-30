

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_documentai_v1document_page_table_table_cell import GoogleCloudDocumentaiV1DocumentPageTableTableCell


class GoogleCloudDocumentaiV1DocumentPageTableTableRow(UniversalBaseModel):
    """
    A row of table cells.
    """

    cells: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageTableTableCell]] = pydantic.Field(
        default=None
    )
    """
    Cells that make up this row.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
