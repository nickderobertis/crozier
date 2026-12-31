

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GitHubStats(UniversalBaseModel):
    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Issues plus pull requests.
    """

    issues: typing.Optional[int] = pydantic.Field(default=None)
    """
    Issue-only count.
    """

    pull_requests: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pullRequests"), pydantic.Field(alias="pullRequests")
    ] = None
    todo: typing.Optional[int] = None
    in_progress: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="inProgress"), pydantic.Field(alias="inProgress")
    ] = None
    done: typing.Optional[int] = None
    completion_rate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="completionRate"),
        pydantic.Field(
            alias="completionRate",
            description='Percentage of `total` that is done, formatted to 2 decimal places. `"0.00"` when there is nothing synced.',
        ),
    ] = None
    """
    Percentage of `total` that is done, formatted to 2 decimal places. `"0.00"` when there is nothing synced.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
