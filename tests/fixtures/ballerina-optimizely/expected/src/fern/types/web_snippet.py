

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .web_snippet_library import WebSnippetLibrary
from .web_snippet_visitor_id_locator_type import WebSnippetVisitorIdLocatorType


class WebSnippet(UniversalBaseModel):
    code_revision: typing.Optional[int] = pydantic.Field(default=None)
    """
    The current revision number of the Project snippet
    """

    enable_force_variation: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enables the option to force yourself into a specific variation on any page
    """

    exclude_disabled_experiments: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Set to true to remove paused and draft Experiment from the snippet
    """

    exclude_names: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Set to true to mask descriptive names
    """

    include_jquery: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Set to true to include jQuery in your snippet
    """

    ip_anonymization: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Set to true to change the last octet of IP addresses to 0 prior to logging
    """

    ip_filter: typing.Optional[str] = pydantic.Field(default=None)
    """
    A regular expression (max 1500 characters) matching ip addresses for filtering out visitors. Matching visitors will still see the Experiment, but they won't be counted in results.
    """

    js_file_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The current size in bytes of the Project snippet
    """

    library: typing.Optional[WebSnippetLibrary] = pydantic.Field(default=None)
    """
    The prefered jQuery library version you would like to use with your snippet. If you do not want to include jQuery, set include_jquery to false
    """

    project_javascript: typing.Optional[str] = pydantic.Field(default=None)
    """
    The javascript code which runs before Optimizely on all pages, regardless of whether or not there is a running Experiment
    """

    visitor_id_locator_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    (BETA) The name of said identifier that locates the visitor id
    """

    visitor_id_locator_type: typing.Optional[WebSnippetVisitorIdLocatorType] = pydantic.Field(default=None)
    """
    (BETA) The type of identifer where the visitor id is located (e.g. cookies, query param)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
