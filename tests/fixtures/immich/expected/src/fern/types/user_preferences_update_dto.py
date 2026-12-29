

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .albums_update import AlbumsUpdate
from .avatar_update import AvatarUpdate
from .cast_update import CastUpdate
from .download_update import DownloadUpdate
from .email_notifications_update import EmailNotificationsUpdate
from .folders_update import FoldersUpdate
from .memories_update import MemoriesUpdate
from .people_update import PeopleUpdate
from .purchase_update import PurchaseUpdate
from .ratings_update import RatingsUpdate
from .recently_added_update import RecentlyAddedUpdate
from .shared_links_update import SharedLinksUpdate
from .tags_update import TagsUpdate


class UserPreferencesUpdateDto(UniversalBaseModel):
    albums: typing.Optional[AlbumsUpdate] = None
    avatar: typing.Optional[AvatarUpdate] = None
    cast: typing.Optional[CastUpdate] = None
    download: typing.Optional[DownloadUpdate] = None
    email_notifications: typing_extensions.Annotated[
        typing.Optional[EmailNotificationsUpdate],
        FieldMetadata(alias="emailNotifications"),
        pydantic.Field(alias="emailNotifications"),
    ] = None
    folders: typing.Optional[FoldersUpdate] = None
    memories: typing.Optional[MemoriesUpdate] = None
    people: typing.Optional[PeopleUpdate] = None
    purchase: typing.Optional[PurchaseUpdate] = None
    ratings: typing.Optional[RatingsUpdate] = None
    recently_added: typing_extensions.Annotated[
        typing.Optional[RecentlyAddedUpdate],
        FieldMetadata(alias="recentlyAdded"),
        pydantic.Field(alias="recentlyAdded"),
    ] = None
    shared_links: typing_extensions.Annotated[
        typing.Optional[SharedLinksUpdate], FieldMetadata(alias="sharedLinks"), pydantic.Field(alias="sharedLinks")
    ] = None
    tags: typing.Optional[TagsUpdate] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
