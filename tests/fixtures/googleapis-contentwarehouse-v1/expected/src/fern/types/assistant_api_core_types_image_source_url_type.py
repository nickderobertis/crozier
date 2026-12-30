

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesImageSourceUrlType(enum.StrEnum):
    """
    Type of the source url.
    """

    DEFAULT_URL_TYPE = "DEFAULT_URL_TYPE"
    LOTTIE = "LOTTIE"
    DUO_CLIENT = "DUO_CLIENT"
    CONTACT_ID = "CONTACT_ID"
    GLIDE_CACHE_ID = "GLIDE_CACHE_ID"

    def visit(
        self,
        default_url_type: typing.Callable[[], T_Result],
        lottie: typing.Callable[[], T_Result],
        duo_client: typing.Callable[[], T_Result],
        contact_id: typing.Callable[[], T_Result],
        glide_cache_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesImageSourceUrlType.DEFAULT_URL_TYPE:
            return default_url_type()
        if self is AssistantApiCoreTypesImageSourceUrlType.LOTTIE:
            return lottie()
        if self is AssistantApiCoreTypesImageSourceUrlType.DUO_CLIENT:
            return duo_client()
        if self is AssistantApiCoreTypesImageSourceUrlType.CONTACT_ID:
            return contact_id()
        if self is AssistantApiCoreTypesImageSourceUrlType.GLIDE_CACHE_ID:
            return glide_cache_id()
