

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StackResponse(UniversalBaseModel):
    """
    Stack metadata plus its ordered picture ids.

    Also covers the unstacked response from ``get_stack_for_picture``
    (``{"stack_id": None, "picture_ids": []}``) and the stack-deleted response
    from ``remove_stack_members`` (``{"status", "stack_id": None,
    "picture_ids"}``), so all fields are optional and ``extra="allow"``.
    """

    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    picture_ids: typing.Optional[typing.List[int]] = None
    stack_id: typing.Optional[int] = None
    status: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
