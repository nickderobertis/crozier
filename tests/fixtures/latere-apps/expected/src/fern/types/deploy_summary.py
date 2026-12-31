

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deploy_summary_kind import DeploySummaryKind
from .thumbnail import Thumbnail


class DeploySummary(UniversalBaseModel):
    """
    A deploy as an app's `current_deploy` and `latest_preview` show it.
    """

    commit_sha: str = pydantic.Field()
    """
    The commit the deploy serves, 40 hex characters; null for a deploy that has none. A session that works on the app starts from `current_deploy.commit_sha`, else `latest_preview.commit_sha`.
    """

    id: str
    kind: DeploySummaryKind
    live_at: dt.datetime = pydantic.Field()
    """
    When the deploy reached `live`. Null until then.
    """

    ready_at: dt.datetime = pydantic.Field()
    """
    When the deploy reached `ready`. Null until then.
    """

    seq: int
    status: str = pydantic.Field()
    """
    The deploy's status; `live` or `superseded` for a release, `ready` for a preview.
    """

    thumbnail: Thumbnail = pydantic.Field()
    """
    The deploy's picture; null until one is captured.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
