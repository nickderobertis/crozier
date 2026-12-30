

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingConverterLocalizedAlternateNameAnnotationSource(enum.StrEnum):
    HTTP = "HTTP"
    HTML = "HTML"
    SITEMAP = "SITEMAP"

    def visit(
        self,
        http: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
        sitemap: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingConverterLocalizedAlternateNameAnnotationSource.HTTP:
            return http()
        if self is IndexingConverterLocalizedAlternateNameAnnotationSource.HTML:
            return html()
        if self is IndexingConverterLocalizedAlternateNameAnnotationSource.SITEMAP:
            return sitemap()
