

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_pronoun_entry import SocialGraphApiProtoPronounEntry


class SocialGraphApiProtoPronounData(UniversalBaseModel):
    """
    Design doc: go/pronouns-backend Represents a user's preferred pronouns.
    """

    pronoun_entry: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialGraphApiProtoPronounEntry]],
        FieldMetadata(alias="pronounEntry"),
        pydantic.Field(alias="pronounEntry"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
