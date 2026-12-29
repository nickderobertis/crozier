

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SmearedWebLandingPageEntry(UniversalBaseModel):
    """
    For legacy purposes, cdocs contain a repeated list of *Entry, whereas it's more convenient elsewhere to contain this information within its own protocol buffer.
    """

    imagesearch_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imagesearchDocid"),
        pydantic.Field(alias="imagesearchDocid", description="Source imagesearch docid"),
    ] = None
    """
    Source imagesearch docid
    """

    web_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webDocid"),
        pydantic.Field(alias="webDocid", description="Docid of web landing page"),
    ] = None
    """
    Docid of web landing page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
