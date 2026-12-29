

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .form_border_radius import FormBorderRadius
from .form_captcha_provider import FormCaptchaProvider
from .form_dark_mode import FormDarkMode
from .form_property import FormProperty
from .form_size import FormSize
from .form_submission_retention_unit import FormSubmissionRetentionUnit
from .form_theme import FormTheme
from .form_visibility import FormVisibility
from .form_width import FormWidth


class Form(UniversalBaseModel):
    id: typing.Optional[float] = pydantic.Field(default=None)
    """
    The unique identifier for the form.
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL-friendly slug for the form.
    """

    workspace_id: typing.Optional[float] = pydantic.Field(default=None)
    """
    ID of the workspace that owns the form.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the form.
    """

    visibility: typing.Optional[FormVisibility] = pydantic.Field(default=None)
    """
    The current visibility state of the form.
    """

    tags: typing.Optional[typing.List[str]] = None
    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Two-letter ISO language code.
    """

    custom_domain: typing.Optional[str] = None
    theme: typing.Optional[FormTheme] = None
    font_family: typing.Optional[str] = None
    color: typing.Optional[str] = None
    dark_mode: typing.Optional[FormDarkMode] = None
    width: typing.Optional[FormWidth] = None
    size: typing.Optional[FormSize] = None
    border_radius: typing.Optional[FormBorderRadius] = None
    layout_rtl: typing.Optional[bool] = None
    uppercase_labels: typing.Optional[bool] = None
    cover_picture: typing.Optional[str] = None
    logo_picture: typing.Optional[str] = None
    no_branding: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to hide the OpnForm branding.
    """

    transparent_background: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Transparent background when form is embedded.
    """

    submit_button_text: typing.Optional[str] = None
    submitted_text: typing.Optional[str] = None
    redirect_url: typing.Optional[str] = None
    re_fillable: typing.Optional[bool] = None
    re_fill_button_text: typing.Optional[str] = None
    confetti_on_submission: typing.Optional[bool] = None
    show_progress_bar: typing.Optional[bool] = None
    submission_retention_value: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of retention units before a submission is permanently deleted. Set this and submission_retention_unit to null to disable automatic deletion.
    """

    submission_retention_unit: typing.Optional[FormSubmissionRetentionUnit] = pydantic.Field(default=None)
    """
    Calendar unit used by submission_retention_value. Both retention fields must be provided together.
    """

    closes_at: typing.Optional[dt.datetime] = None
    closed_text: typing.Optional[str] = None
    max_submissions_count: typing.Optional[int] = None
    max_submissions_reached_text: typing.Optional[str] = None
    auto_save: typing.Optional[bool] = None
    auto_focus: typing.Optional[bool] = None
    enable_partial_submissions: typing.Optional[bool] = None
    editable_submissions: typing.Optional[bool] = None
    editable_submissions_button_text: typing.Optional[str] = None
    password: typing.Optional[str] = None
    use_captcha: typing.Optional[bool] = None
    captcha_provider: typing.Optional[FormCaptchaProvider] = None
    can_be_indexed: typing.Optional[bool] = None
    seo_meta: typing.Optional[typing.Dict[str, typing.Any]] = None
    custom_code: typing.Optional[str] = None
    database_fields_update: typing.Optional[typing.List[typing.Any]] = None
    properties: typing.Optional[typing.List[FormProperty]] = pydantic.Field(default=None)
    """
    An array of field and layout blocks that make up the form.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
