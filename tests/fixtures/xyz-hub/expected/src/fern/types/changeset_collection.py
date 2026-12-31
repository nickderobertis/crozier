

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .changeset import Changeset


class ChangesetCollection(UniversalBaseModel):
    """
    A ChangesetCollection JSON object. It contains a subset of the Changesets of a space. The subset is defined by a "startVersion" and an "endVersion".
    """

    type: typing.Optional[str] = None
    start_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startVersion"),
        pydantic.Field(alias="startVersion", description="The version of the newest included Changeset."),
    ] = None
    """
    The version of the newest included Changeset.
    """

    end_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endVersion"),
        pydantic.Field(alias="endVersion", description="The version of the oldest included Changeset."),
    ] = None
    """
    The version of the oldest included Changeset.
    """

    versions: typing.Optional[typing.Dict[str, Changeset]] = pydantic.Field(default=None)
    """
    The map of Changesets where the key is the version of each Changeset.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(alias="nextPageToken", description="The handle of the next batch."),
    ] = None
    """
    The handle of the next batch.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
