

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .annotation_tag import AnnotationTag
from .annotation_visibility import AnnotationVisibility


class Annotation(UniversalBaseModel):
    id: int
    app_id: typing_extensions.Annotated[int, FieldMetadata(alias="appId"), pydantic.Field(alias="appId")]
    body: str = pydantic.Field()
    """
    Markdown.
    """

    tag: AnnotationTag
    visibility: AnnotationVisibility = pydantic.Field()
    """
    Notes flagged `private` are unconditionally excluded from audit-bundle exports.
    """

    updated_at: typing_extensions.Annotated[int, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]
    deleted_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="Set during the 30-second soft-delete window; null if active."),
    ] = None
    """
    Set during the 30-second soft-delete window; null if active.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
