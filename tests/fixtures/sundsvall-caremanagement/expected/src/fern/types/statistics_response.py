

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assignee_count import AssigneeCount
from .status_count import StatusCount


class StatisticsResponse(UniversalBaseModel):
    """
    Aggregated errand statistics for the caseworker interface
    """

    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of errands in the selection
    """

    by_status: typing_extensions.Annotated[
        typing.Optional[typing.List[StatusCount]],
        FieldMetadata(alias="byStatus"),
        pydantic.Field(alias="byStatus", description="Number of errands per status"),
    ] = None
    """
    Number of errands per status
    """

    by_assignee: typing_extensions.Annotated[
        typing.Optional[typing.List[AssigneeCount]],
        FieldMetadata(alias="byAssignee"),
        pydantic.Field(alias="byAssignee", description="Number of errands per assigned user"),
    ] = None
    """
    Number of errands per assigned user
    """

    unassigned: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of errands without an assigned user
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
