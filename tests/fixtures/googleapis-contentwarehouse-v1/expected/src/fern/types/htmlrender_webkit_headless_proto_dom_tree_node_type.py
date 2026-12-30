

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoDomTreeNodeType(enum.StrEnum):
    ELEMENT_NODE = "ELEMENT_NODE"
    ATTRIBUTE_NODE = "ATTRIBUTE_NODE"
    TEXT_NODE = "TEXT_NODE"
    CDATA_SECTION_NODE = "CDATA_SECTION_NODE"
    ENTITY_REFERENCE_NODE = "ENTITY_REFERENCE_NODE"
    ENTITY_NODE = "ENTITY_NODE"
    PROCESSING_INSTRUCTION_NODE = "PROCESSING_INSTRUCTION_NODE"
    COMMENT_NODE = "COMMENT_NODE"
    DOCUMENT_NODE = "DOCUMENT_NODE"
    DOCUMENT_TYPE_NODE = "DOCUMENT_TYPE_NODE"
    DOCUMENT_FRAGMENT_NODE = "DOCUMENT_FRAGMENT_NODE"
    NOTATION_NODE = "NOTATION_NODE"
    XPATH_NAMESPACE_NODE = "XPATH_NAMESPACE_NODE"
    SHADOW_ROOT_NODE = "SHADOW_ROOT_NODE"

    def visit(
        self,
        element_node: typing.Callable[[], T_Result],
        attribute_node: typing.Callable[[], T_Result],
        text_node: typing.Callable[[], T_Result],
        cdata_section_node: typing.Callable[[], T_Result],
        entity_reference_node: typing.Callable[[], T_Result],
        entity_node: typing.Callable[[], T_Result],
        processing_instruction_node: typing.Callable[[], T_Result],
        comment_node: typing.Callable[[], T_Result],
        document_node: typing.Callable[[], T_Result],
        document_type_node: typing.Callable[[], T_Result],
        document_fragment_node: typing.Callable[[], T_Result],
        notation_node: typing.Callable[[], T_Result],
        xpath_namespace_node: typing.Callable[[], T_Result],
        shadow_root_node: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.ELEMENT_NODE:
            return element_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.ATTRIBUTE_NODE:
            return attribute_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.TEXT_NODE:
            return text_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.CDATA_SECTION_NODE:
            return cdata_section_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.ENTITY_REFERENCE_NODE:
            return entity_reference_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.ENTITY_NODE:
            return entity_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.PROCESSING_INSTRUCTION_NODE:
            return processing_instruction_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.COMMENT_NODE:
            return comment_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.DOCUMENT_NODE:
            return document_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.DOCUMENT_TYPE_NODE:
            return document_type_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.DOCUMENT_FRAGMENT_NODE:
            return document_fragment_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.NOTATION_NODE:
            return notation_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.XPATH_NAMESPACE_NODE:
            return xpath_namespace_node()
        if self is HtmlrenderWebkitHeadlessProtoDomTreeNodeType.SHADOW_ROOT_NODE:
            return shadow_root_node()
