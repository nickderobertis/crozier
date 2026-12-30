

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageQualitySensitiveMediaOrPeopleEntities(UniversalBaseModel):
    """
    Goldmine annotation in the CDoc to store the hrid of the 5 entities with higher topicality in the document. Used by the Skin Tone Twiddler to determine if the result set shows mostly one specific KG entity. go/result-set-signal
    """

    media_entities_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="mediaEntitiesId"),
        pydantic.Field(
            alias="mediaEntitiesId",
            description="Similar to above, but for media entities (movie name, fictional character, musical band)",
        ),
    ] = None
    """
    Similar to above, but for media entities (movie name, fictional character, musical band)
    """

    people_entities_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="peopleEntitiesId"),
        pydantic.Field(
            alias="peopleEntitiesId", description="hrid of the 5 people entities with higher topicality in the document"
        ),
    ] = None
    """
    hrid of the 5 people entities with higher topicality in the document
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
