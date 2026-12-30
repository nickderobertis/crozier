

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_document_group import EnterpriseTopazSidekickDocumentGroup


class EnterpriseTopazSidekickPersonalizedDocsCardProto(UniversalBaseModel):
    """
    Personalized docs card proto.
    """

    document_group: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickDocumentGroup]],
        FieldMetadata(alias="documentGroup"),
        pydantic.Field(alias="documentGroup", description="Document group."),
    ] = None
    """
    Document group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickPersonalizedDocsCardProto)
