

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExtraSnippetInfoResponseTidbitAnchorInfo(UniversalBaseModel):
    """
    this information is specific to anchors and is only returned if type == ANCHOR
    """

    offdomain_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="offdomainCount"), pydantic.Field(alias="offdomainCount")
    ] = None
    ondomain_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ondomainCount"), pydantic.Field(alias="ondomainCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
