

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UsageCodeInterpreterSessionsResult(UniversalBaseModel):
    """
    The aggregated code interpreter sessions usage details of the specific time bucket.
    """

    num_sessions: int = pydantic.Field()
    """
    The number of code interpreter sessions.
    """

    project_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    When `group_by=project_id`, this field provides the project ID of the grouped usage result.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
