

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchEntityGroupInfo(UniversalBaseModel):
    collection_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="collectionId"),
        pydantic.Field(alias="collectionId", description="Collection id."),
    ] = None
    """
    Collection id.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Label for this anchor group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
