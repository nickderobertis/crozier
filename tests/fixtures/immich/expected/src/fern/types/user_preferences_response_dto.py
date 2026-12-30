

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .albums_response import AlbumsResponse
from .cast_response import CastResponse
from .download_response import DownloadResponse
from .email_notifications_response import EmailNotificationsResponse
from .folders_response import FoldersResponse
from .memories_response import MemoriesResponse
from .people_response import PeopleResponse
from .purchase_response import PurchaseResponse
from .ratings_response import RatingsResponse
from .recently_added_response import RecentlyAddedResponse
from .shared_links_response import SharedLinksResponse
from .tags_response import TagsResponse


class UserPreferencesResponseDto(UniversalBaseModel):
    albums: AlbumsResponse
    cast: CastResponse
    download: DownloadResponse
    email_notifications: typing_extensions.Annotated[
        EmailNotificationsResponse,
        FieldMetadata(alias="emailNotifications"),
        pydantic.Field(alias="emailNotifications"),
    ]
    folders: FoldersResponse
    memories: MemoriesResponse
    people: PeopleResponse
    purchase: PurchaseResponse
    ratings: RatingsResponse
    recently_added: typing_extensions.Annotated[
        RecentlyAddedResponse, FieldMetadata(alias="recentlyAdded"), pydantic.Field(alias="recentlyAdded")
    ]
    shared_links: typing_extensions.Annotated[
        SharedLinksResponse, FieldMetadata(alias="sharedLinks"), pydantic.Field(alias="sharedLinks")
    ]
    tags: TagsResponse

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
