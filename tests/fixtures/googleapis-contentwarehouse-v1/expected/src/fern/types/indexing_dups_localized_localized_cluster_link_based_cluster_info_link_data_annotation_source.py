

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkDataAnnotationSource(enum.StrEnum):
    HTTP = "HTTP"
    HTML = "HTML"
    SITEMAP = "SITEMAP"

    def visit(
        self,
        http: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
        sitemap: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkDataAnnotationSource.HTTP:
            return http()
        if self is IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkDataAnnotationSource.HTML:
            return html()
        if self is IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkDataAnnotationSource.SITEMAP:
            return sitemap()
