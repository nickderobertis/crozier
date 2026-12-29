

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CloudSharepointDataSource(UniversalBaseModel):
    supports_access_control: typing.Optional[bool] = None
    site_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the SharePoint site to download from.
    """

    site_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the SharePoint site to download from.
    """

    folder_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path of the Sharepoint folder to read from.
    """

    folder_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the Sharepoint folder to read from.
    """

    drive_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Sharepoint drive to read from.
    """

    client_id: str = pydantic.Field()
    """
    The client ID to use for authentication.
    """

    client_secret: str = pydantic.Field()
    """
    The client secret to use for authentication.
    """

    tenant_id: str = pydantic.Field()
    """
    The tenant ID to use for authentication.
    """

    required_exts: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of required file extensions.
    """

    get_permissions: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to get permissions for the sharepoint site.
    """

    include_path_patterns: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of regex patterns for file paths to include. Full paths (including filename) must match at least one pattern to be included. Example: ['/reports/', '/docs/.*\\.pdf$', '^Report.*\\.pdf$']
    """

    exclude_path_patterns: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of regex patterns for file paths to exclude. Files whose paths (including filename) match any pattern will be excluded. Example: ['/temp/', '/backup/', '\\.git/', '\\.tmp$', '^~']
    """

    class_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
