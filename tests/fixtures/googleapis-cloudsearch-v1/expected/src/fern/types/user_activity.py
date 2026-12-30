

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_activity import QueryActivity


class UserActivity(UniversalBaseModel):
    """
    User's single or bulk query activity. This can be a logging query or deletion query.
    """

    query_activity: typing_extensions.Annotated[
        typing.Optional[QueryActivity],
        FieldMetadata(alias="queryActivity"),
        pydantic.Field(alias="queryActivity", description="Contains data which needs to be logged/removed."),
    ] = None
    """
    Contains data which needs to be logged/removed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
