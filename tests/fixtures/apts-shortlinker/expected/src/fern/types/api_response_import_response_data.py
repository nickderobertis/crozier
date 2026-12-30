

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .import_failed_item import ImportFailedItem


class ApiResponseImportResponseData(UniversalBaseModel):
    """
    导入响应
    """

    failed_count: int
    failed_items: typing.List[ImportFailedItem]
    skipped_count: int
    success_count: int
    total_rows: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
