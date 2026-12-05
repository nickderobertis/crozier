

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_errors_data_item import BatchErrorsDataItem


class BatchErrors(UniversalBaseModel):
    object: typing.Optional[str] = pydantic.Field(default=None)
    """
    The object type, which is always `list`.
    """

    data: typing.Optional[typing.List[BatchErrorsDataItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
