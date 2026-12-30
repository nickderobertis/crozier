

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_sciencelit_subject_heading import NlpSciencelitSubjectHeading


class NlpSciencelitMeshHeading(UniversalBaseModel):
    """
    A full Mesh Heading containing a descriptor and optionally multiple qualifiers. https://www.nlm.nih.gov/bsd/licensee/elements_descriptions.html#meshheadinglist
    """

    mesh_descriptor: typing_extensions.Annotated[
        typing.Optional[NlpSciencelitSubjectHeading],
        FieldMetadata(alias="meshDescriptor"),
        pydantic.Field(alias="meshDescriptor"),
    ] = None
    mesh_qualifier: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSciencelitSubjectHeading]],
        FieldMetadata(alias="meshQualifier"),
        pydantic.Field(alias="meshQualifier"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
