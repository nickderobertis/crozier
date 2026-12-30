

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudDocumentaiV1DocumentEntityRelation(UniversalBaseModel):
    """
    Relationship between Entities.
    """

    object_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectId"),
        pydantic.Field(alias="objectId", description="Object entity id."),
    ] = None
    """
    Object entity id.
    """

    relation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Relationship description.
    """

    subject_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subjectId"),
        pydantic.Field(alias="subjectId", description="Subject entity id."),
    ] = None
    """
    Subject entity id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
