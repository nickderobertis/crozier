

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CompositeDocForwardingDup(UniversalBaseModel):
    """
    The top forwarding dups of the canonical url. (note: it may actually include some dups that are NOT used for forwarding data but for making "info:" complete)
    """

    ecn: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the url's webmirror equivalence class.
    """

    ecn_fp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ecnFp"), pydantic.Field(alias="ecnFp")
    ] = None
    purposes: typing.Optional[int] = pydantic.Field(default=None)
    """
    The purpose(s) of the forwarding dup indicating if it is used for forwarding signal/anchors generally, or only for forwarding some specific signal (e.g. navboost), or for some other purposes (e.g., not for forwarding any data but for making "info:" complete). See indexing/dups/public/dups.h for more details.
    """

    raw_pagerank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rawPagerank"),
        pydantic.Field(alias="rawPagerank", description="Raw pagerank of the url."),
    ] = None
    """
    Raw pagerank of the url.
    """

    repid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The webmirror repid of the forwarding dup.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the forwarding dup.
    """

    urlencoding: typing.Optional[int] = pydantic.Field(default=None)
    """
    The encoding of the url (see webutil/urlencoding for details).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
