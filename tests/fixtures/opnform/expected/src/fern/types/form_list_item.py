

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .form_list_item_visibility import FormListItemVisibility


class FormListItem(UniversalBaseModel):
    """
    A lightweight form summary returned by list endpoints. Use the Get Form endpoint to retrieve full form details including properties.
    """

    id: typing.Optional[float] = pydantic.Field(default=None)
    """
    The unique identifier for the form.
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL-friendly slug for the form.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the form.
    """

    visibility: typing.Optional[FormListItemVisibility] = pydantic.Field(default=None)
    """
    The current visibility state of the form.
    """

    tags: typing.Optional[typing.List[str]] = None
    views_count: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total number of form views.
    """

    submissions_count: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total number of completed submissions.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO 8601 timestamp of when the form was created.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO 8601 timestamp of when the form was last modified.
    """

    last_edited_human: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable time since last edit (e.g., "2 hours ago").
    """

    closes_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the form will close for submissions.
    """

    is_closed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the form is currently closed.
    """

    max_submissions_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of submissions allowed.
    """

    max_number_of_submissions_reached: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the submission limit has been reached.
    """

    is_pro: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the form's workspace has a Pro subscription.
    """

    workspace_id: typing.Optional[float] = pydantic.Field(default=None)
    """
    ID of the workspace that owns the form.
    """

    share_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Public URL to share the form.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
