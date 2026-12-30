

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_PLATFORM = "https://www.googleapis.com/auth/cloud-platform"
    """
    See, edit, configure, and delete your Google Cloud data and see the email address for your Google Account.
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_PLATFORM_READ_ONLY = "https://www.googleapis.com/auth/cloud-platform.read-only"
    """
    View your data across Google Cloud services and see the email address of your Google Account
    """

    def visit(
        self,
        https_www_googleapis_com_auth_cloud_platform: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_platform_read_only: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_PLATFORM:
            return https_www_googleapis_com_auth_cloud_platform()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_PLATFORM_READ_ONLY:
            return https_www_googleapis_com_auth_cloud_platform_read_only()
