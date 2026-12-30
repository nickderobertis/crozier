

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MobilePerDocData(UniversalBaseModel):
    """
    Note: This message is also in the RTUpdate protocol buffer.
    """

    flags: typing.Optional[int] = None
    mobileurl: typing.Optional[str] = pydantic.Field(default=None)
    """
    DEPRECATED: Url of the mobile version of the document. This is set during canonicalization if we do not know that the Web url also serves the mobile version.
    """

    transcoded_page_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="transcodedPageScore"),
        pydantic.Field(
            alias="transcodedPageScore",
            description="DEPRECATED: The transcoded page quality repesented in 7-bits range from 0 to 127.",
        ),
    ] = None
    """
    DEPRECATED: The transcoded page quality repesented in 7-bits range from 0 to 127.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
