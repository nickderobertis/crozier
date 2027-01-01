

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Note(UniversalBaseModel):
    """
    Note attached to an errand
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    errand_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandId"),
        pydantic.Field(alias="errandId", description="Errand id this note belongs to"),
    ] = None
    """
    Errand id this note belongs to
    """

    body: typing.Optional[str] = pydantic.Field(default=None)
    """
    Note body
    """

    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    Author user id
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created timestamp
    """

    modified_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modifiedBy"),
        pydantic.Field(alias="modifiedBy", description="User id of the last editor"),
    ] = None
    """
    User id of the last editor
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last modified timestamp; null until the note has been edited
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
