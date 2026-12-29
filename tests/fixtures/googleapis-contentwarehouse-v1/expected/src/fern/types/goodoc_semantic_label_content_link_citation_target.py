

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocSemanticLabelContentLinkCitationTarget(UniversalBaseModel):
    """
    For SCHOLARLY_CITATION labels:
    """

    authors: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Authors"),
        pydantic.Field(alias="Authors", description="separated by semicolons"),
    ] = None
    """
    separated by semicolons
    """

    bib_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="BibKey"), pydantic.Field(alias="BibKey")
    ] = None
    confidence: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Confidence"), pydantic.Field(alias="Confidence")
    ] = None
    title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Title"), pydantic.Field(alias="Title")
    ] = None
    year: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Year"), pydantic.Field(alias="Year")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
