

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_actions_item import AppActionsItem
from .app_cluster import AppCluster
from .app_health import AppHealth
from .app_state import AppState
from .deploy_summary import DeploySummary
from .owner import Owner
from .repository import Repository
from .session_ref import SessionRef
from .settings import Settings
from .thumbnail import Thumbnail
from .visibility import Visibility


class App(UniversalBaseModel):
    """
    An app as every answer carries it.
    """

    actions: typing.List[AppActionsItem] = pydantic.Field()
    """
    What the caller may do with the app now, in the order to show them. `unpublish` is offered on an active app, `publish` on one its owner unpublished, never on one the platform paused; an app being deleted offers none. Each action is still decided when it is taken.
    """

    cluster: AppCluster
    created_at: dt.datetime
    current_deploy: DeploySummary = pydantic.Field()
    """
    The deploy the app's address serves; null before the first release.
    """

    env_pending: bool = pydantic.Field()
    """
    Reserved. Always false in this version.
    """

    health: AppHealth = pydantic.Field()
    """
    The health of the app's live deploy; `none` when it has none.
    """

    id: str = pydantic.Field()
    """
    The app's id, which never changes. It is also the id of its repository.
    """

    latest_preview: DeploySummary = pydantic.Field()
    """
    The newest ready preview; null when none is ready.
    """

    name: str = pydantic.Field()
    """
    The display name.
    """

    owner: Owner
    pending_deploy: bool = pydantic.Field()
    """
    Reserved. Always false in this version.
    """

    preview_url: str = pydantic.Field()
    """
    The address of the app's newest preview.
    """

    published_at: dt.datetime = pydantic.Field()
    """
    When the deploy the app's address serves went live; null before the first release. An unpublished app keeps it.
    """

    published_by_session: SessionRef = pydantic.Field()
    """
    The session the commit the app's address serves names, the session that last published it; null before the first release and for a commit that names none. An attribution to show, which grants nothing: open the session through the session service, which decides whether the caller may.
    """

    repository: Repository
    restored: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Present, and true, only in the answer of a create that restored a deleted app.
    """

    session: SessionRef = pydantic.Field()
    """
    The session whose agent created the app; null for an app a person created, and for an older app whose session could not be derived.
    """

    settings: Settings
    slug: str = pydantic.Field()
    """
    The app's slug, which is its address and names it in every route.
    """

    slug_generated: bool = pydantic.Field()
    """
    True in the answer of a create that named no slug, whose slug was derived from the name or generated. False in every other answer.
    """

    state: AppState = pydantic.Field()
    """
    `paused` while the app is unpublished, by its owner or by the platform, which `settings.paused_by` names; `deleting` from the delete until the deletion has finished, after which the app is no longer answered.
    """

    thumbnail: Thumbnail = pydantic.Field()
    """
    The app's picture: the current deploy's, else the latest preview's, else, while neither has one, the picture of the app's newest deploy that has one, so a new deploy shows the app's last picture until its own is taken; null when none has one. The `url` names the deploy whose picture it is.
    """

    updated_at: dt.datetime
    url: str = pydantic.Field()
    """
    The app's address, which serves its live release.
    """

    visibility: Visibility

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
