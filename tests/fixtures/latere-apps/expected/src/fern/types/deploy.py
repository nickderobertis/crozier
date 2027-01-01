

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .component import Component
from .deploy_client import DeployClient
from .deploy_error import DeployError
from .deploy_kind import DeployKind
from .deploy_status import DeployStatus
from .thumbnail import Thumbnail


class Deploy(UniversalBaseModel):
    """
    One build of an app, a preview or a release.
    """

    built_at: dt.datetime = pydantic.Field()
    """
    When the deploy reached `built`. Null until then.
    """

    client: DeployClient = pydantic.Field()
    """
    What created the deploy.
    """

    commit_sha: str = pydantic.Field()
    """
    The commit that was built. Null when the deploy records none.
    """

    components: typing.List[Component] = pydantic.Field()
    """
    What the deploy builds.
    """

    created_at: dt.datetime
    created_by: str = pydantic.Field()
    """
    The subject that created the deploy. For a push it is the pusher, as `<issuer>|<subject>`.
    """

    error: DeployError
    finished_at: dt.datetime = pydantic.Field()
    """
    When the deploy reached `failed` or `canceled`. Null on a deploy that did neither.
    """

    from_deploy: str = pydantic.Field()
    """
    For the deploy of a release, the id of the preview whose build it serves. Null otherwise.
    """

    id: str
    kind: DeployKind = pydantic.Field()
    """
    The kind of the component that serves `/`.
    """

    live_at: dt.datetime = pydantic.Field()
    """
    When the deploy reached `live`. Null until then.
    """

    logs_url: str = pydantic.Field()
    """
    The path this installation serves the deploy's build log at: the route `/v1/deploys/{id}/logs`, with the base path in the place of `/v1` when the API is served under one.
    """

    preview: bool = pydantic.Field()
    """
    True for a preview, false for the deploy of a release.
    """

    preview_url: str = pydantic.Field()
    """
    The deploy's own address, the first 8 hexadecimal digits of its id before the app's slug.
    """

    ready_at: dt.datetime = pydantic.Field()
    """
    When the deploy reached `ready`. Null until then.
    """

    ref: str = pydantic.Field()
    """
    The branch or tag that was pushed, as a full reference name.
    """

    seq: int = pydantic.Field()
    """
    The deploy's number within its app.
    """

    started_at: dt.datetime = pydantic.Field()
    """
    When the deploy reached `building`. Null until then.
    """

    status: DeployStatus
    thumbnail: Thumbnail = pydantic.Field()
    """
    The deploy's screenshot; null until it is taken, and when it could not be or the deploy's files are deleted.
    """

    url: str = pydantic.Field()
    """
    The app's address.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
