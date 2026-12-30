

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSciencelitSubjectHeading(UniversalBaseModel):
    """
    A subject heading from Mesh
    """

    id: typing.Optional[str] = None
    major_topic: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="majorTopic"), pydantic.Field(alias="majorTopic")
    ] = None
    term: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
