

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssigneeCount(UniversalBaseModel):
    """
    Number of errands assigned to a given user
    """

    assigned_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assignedUserId"),
        pydantic.Field(alias="assignedUserId", description="The assigned user id"),
    ] = None
    """
    The assigned user id
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of errands assigned to the user
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
