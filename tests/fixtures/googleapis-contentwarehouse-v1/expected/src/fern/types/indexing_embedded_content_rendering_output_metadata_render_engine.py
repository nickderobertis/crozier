

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingEmbeddedContentRenderingOutputMetadataRenderEngine(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    BLINK_HEADLESS = "BLINK_HEADLESS"
    CHROME_HEADLESS = "CHROME_HEADLESS"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        blink_headless: typing.Callable[[], T_Result],
        chrome_headless: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingEmbeddedContentRenderingOutputMetadataRenderEngine.UNKNOWN:
            return unknown()
        if self is IndexingEmbeddedContentRenderingOutputMetadataRenderEngine.BLINK_HEADLESS:
            return blink_headless()
        if self is IndexingEmbeddedContentRenderingOutputMetadataRenderEngine.CHROME_HEADLESS:
            return chrome_headless()
