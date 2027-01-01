

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CommonMarkdownFieldsMarkdown(UniversalBaseModel):
    """
    Markdown content part of a manifest file
    """

    manifest: typing.Optional[str] = pydantic.Field(default=None)
    """
    Markdown content shown before installing the manifest
    """

    preinstall: typing.Optional[str] = pydantic.Field(default=None)
    """
    Markdown content to be displayed when showing the plan to install blueprint
    """

    postinstall: typing.Optional[str] = pydantic.Field(default=None)
    """
    Markdown content to be displayed when showing the plan to install blueprint
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
