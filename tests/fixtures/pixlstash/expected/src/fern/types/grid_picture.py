

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GridPicture(UniversalBaseModel):
    """
    A single picture row as returned by the grid listing endpoints.

    Fields are the projection used when ``fields=grid``; all are optional
    because the exact set returned depends on the requested ``fields`` and on
    server-side enrichment (stack counts, guest-score overlay, thumbnail/face
    data added by ``POST /pictures/thumbnails``). Documented for the OpenAPI
    schema only — responses are not filtered against this model, so additional
    fields may be present.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Picture id (primary key).
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Image width in pixels.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Image height in pixels.
    """

    format: typing.Optional[str] = pydantic.Field(default=None)
    """
    File format, e.g. PNG, JPEG, MP4.
    """

    score: typing.Optional[int] = pydantic.Field(default=None)
    """
    Manual star rating (0-5).
    """

    smart_score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Model-predicted aesthetic score.
    """

    smart_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="smartScore"),
        pydantic.Field(alias="smartScore", description="camelCase alias of smart_score (legacy clients)."),
    ] = None
    """
    camelCase alias of smart_score (legacy clients).
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the source file was created.
    """

    imported_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the picture was imported into the vault.
    """

    stack_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Id of the stack this picture belongs to, if any.
    """

    stack_position: typing.Optional[int] = pydantic.Field(default=None)
    """
    Position within its stack; 0 is the stack leader.
    """

    stack_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of pictures in the stack (only set on stack leaders when stack_leaders_only is used).
    """

    tag_uncertainty: typing.Optional[float] = pydantic.Field(default=None)
    """
    Aggregate tag-prediction uncertainty.
    """

    anomaly_tag_uncertainty: typing.Optional[float] = pydantic.Field(default=None)
    """
    Uncertainty restricted to anomaly/problem tags.
    """

    text_score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Relevance score for the active text search, if any.
    """

    reference_folder_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Source reference-folder id for externally-referenced files.
    """

    file_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    Path relative to the image root (omitted when grid_lite=true).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
