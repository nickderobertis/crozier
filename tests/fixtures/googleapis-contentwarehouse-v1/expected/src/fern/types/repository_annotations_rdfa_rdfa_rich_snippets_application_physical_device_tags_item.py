

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPhysicalDeviceTagsItem(enum.StrEnum):
    UNKNOWN_MOBILE = "UNKNOWN_MOBILE"
    IOS_IPHONE_OR_IPOD = "IOS_IPHONE_OR_IPOD"
    IOS_IPAD = "IOS_IPAD"

    def visit(
        self,
        unknown_mobile: typing.Callable[[], T_Result],
        ios_iphone_or_ipod: typing.Callable[[], T_Result],
        ios_ipad: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPhysicalDeviceTagsItem.UNKNOWN_MOBILE:
            return unknown_mobile()
        if self is RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPhysicalDeviceTagsItem.IOS_IPHONE_OR_IPOD:
            return ios_iphone_or_ipod()
        if self is RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPhysicalDeviceTagsItem.IOS_IPAD:
            return ios_ipad()
