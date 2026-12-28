

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .code_block_attribute_content_data import CodeBlockAttributeContentData


class CodeBlockAttributeContentV2(UniversalBaseModel):
    """
    Codeblock attribute content to store encoded snippets of programming language code
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    ContentV2 Reference
    """

    data: CodeBlockAttributeContentData = pydantic.Field()
    """
    CodeBlock attribute content data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
