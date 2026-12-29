

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfoAnnotationSource(enum.StrEnum):
    """
    Information about where the language code was extracted from.
    """

    HTTP = "HTTP"
    HTML = "HTML"
    SITEMAP = "SITEMAP"

    def visit(
        self,
        http: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
        sitemap: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfoAnnotationSource.HTTP:
            return http()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfoAnnotationSource.HTML:
            return html()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfoAnnotationSource.SITEMAP:
            return sitemap()
