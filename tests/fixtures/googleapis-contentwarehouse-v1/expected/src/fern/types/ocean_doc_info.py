

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_doc_tag import OceanDocTag


class OceanDocInfo(UniversalBaseModel):
    """
    Ocean data in docserver results (whole documents)
    """

    doc_tag: typing_extensions.Annotated[
        typing.Optional[OceanDocTag],
        FieldMetadata(alias="docTag"),
        pydantic.Field(alias="docTag", description="data returned with search docresults (snippets)"),
    ] = None
    """
    data returned with search docresults (snippets)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
