

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_links import ResourceLinks


class PostCreditScene(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Post-credit scene ID
    """

    movie_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the movie this scene appears in (mutually exclusive with tvshow_id)
    """

    tvshow_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the TV show this scene appears in (mutually exclusive with movie_id)
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    What happens in the scene
    """

    teases_movie_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the movie this scene teases, if any (mutually exclusive with teases_tvshow_id)
    """

    teases_tvshow_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the TV show this scene teases, if any (mutually exclusive with teases_movie_id)
    """

    is_stinger: typing.Optional[bool] = pydantic.Field(default=None)
    """
    true = mid-credits scene, false = final post-credits scene
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the scene was created in the database
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the scene was last updated
    """

    links: typing_extensions.Annotated[
        typing.Optional[ResourceLinks], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
