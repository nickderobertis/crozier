

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_comment_format import ProjectCommentFormat


class Project(UniversalBaseModel):
    """
    A project represents a unique project object in the system. It includes a great deal of information, some fields of which are calculated and not directly modifiable. Not all fields are available to all users. Fields the user does not have access to will not be returned.
    """

    projectid: typing.Optional[str] = None
    title: str
    author: str
    languages: typing.List[str]
    genre: str
    difficulty: str
    special_day: typing.Optional[str] = None
    project_manager: str
    post_processor: typing.Optional[str] = None
    post_process_verifier: typing.Optional[str] = None
    image_preparer: typing.Optional[str] = None
    text_preparer: typing.Optional[str] = None
    image_source: str
    pg_ebook_number: typing.Optional[int] = None
    comments: typing.Optional[str] = None
    comment_format: typing.Optional[ProjectCommentFormat] = None
    clearance: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field will not be included if the requestor is not authorized to see it
    """

    custom_characters: typing.Optional[str] = None
    character_suites: typing.List[str]
    state: typing.Optional[str] = None
    pages_available: typing.Optional[int] = None
    pages_total: typing.Optional[int] = None
    last_state_change_time: typing.Optional[str] = None
    last_page_done_time: typing.Optional[str] = None
    last_edit_time: typing.Optional[str] = None
    smoothread_deadline: typing.Optional[str] = None
    forum_url: typing.Optional[str] = None
    round_type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
