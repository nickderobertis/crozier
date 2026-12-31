

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .release_status import ReleaseStatus
from .release_via import ReleaseVia


class Release(UniversalBaseModel):
    """
    A release tag of an app, its commit, and the deploys that carry it.
    """

    commit_sha: str = pydantic.Field()
    """
    The commit the tag names. It never changes, because a release tag never moves.
    """

    created_at: dt.datetime
    created_by: str = pydantic.Field()
    """
    The subject that asked for the release. For a push it is the pusher of the tag, as `<issuer>|<subject>`.
    """

    deploy: str = pydantic.Field()
    """
    The id of the deploy that serves the release. Null until it is created.
    """

    id: str
    reason: str = pydantic.Field()
    """
    Why the release has its status: for `superseded` one of `displaced`, `rolled_back` or `overtaken`, for `refused` the reason of the deny, for `failed` the code of the failure. Null on a release that has none.
    """

    released_at: dt.datetime = pydantic.Field()
    """
    Null until the release is live.
    """

    source_deploy: str = pydantic.Field()
    """
    The id of the preview of the release's commit. Null until there is one.
    """

    status: ReleaseStatus
    superseded_at: dt.datetime = pydantic.Field()
    """
    Null until the release is superseded.
    """

    tag: str = pydantic.Field()
    """
    The tag that was pushed.
    """

    via: ReleaseVia = pydantic.Field()
    """
    How the release was asked for.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
