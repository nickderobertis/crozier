

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SolaceTopics(UniversalBaseModel):
    publish_topics: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="publishTopics"), pydantic.Field(alias="publishTopics")
    ] = None
    subscribe_topics: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="subscribeTopics"),
        pydantic.Field(alias="subscribeTopics"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
