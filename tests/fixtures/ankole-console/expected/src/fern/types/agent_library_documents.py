

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_library_document_item import AgentLibraryDocumentItem


class AgentLibraryDocuments(UniversalBaseModel):
    confidentiality_policy: AgentLibraryDocumentItem
    design: AgentLibraryDocumentItem
    mission: AgentLibraryDocumentItem
    soul: AgentLibraryDocumentItem

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
