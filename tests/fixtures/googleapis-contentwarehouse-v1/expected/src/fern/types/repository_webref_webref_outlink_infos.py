

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_webref_outlink_info import RepositoryWebrefWebrefOutlinkInfo


class RepositoryWebrefWebrefOutlinkInfos(UniversalBaseModel):
    """
    Information about the outlinks of an annotated document. Next available tag: 3
    """

    outlink_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefWebrefOutlinkInfo]],
        FieldMetadata(alias="outlinkInfo"),
        pydantic.Field(
            alias="outlinkInfo",
            description="Information about each target URL referred to in the document's outlinks. If a given URL has multiple links, they are grouped in a single WebrefLinkInfo.",
        ),
    ] = None
    """
    Information about each target URL referred to in the document's outlinks. If a given URL has multiple links, they are grouped in a single WebrefLinkInfo.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
