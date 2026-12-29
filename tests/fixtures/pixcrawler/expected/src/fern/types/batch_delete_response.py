

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BatchDeleteResponse(UniversalBaseModel):
    """
    Response from batch delete operation.
    """

    deleted_count: int = pydantic.Field()
    """
    Number of successfully deleted items
    """

    failed_ids: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    List of IDs that failed to delete
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
