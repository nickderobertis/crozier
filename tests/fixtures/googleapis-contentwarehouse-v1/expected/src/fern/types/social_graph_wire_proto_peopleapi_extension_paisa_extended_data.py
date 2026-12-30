

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphWireProtoPeopleapiExtensionPaisaExtendedData(UniversalBaseModel):
    """
    Next tag number: 3
    """

    actor_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="actorId"),
        pydantic.Field(
            alias="actorId", description="Actor ID of the person, if available (if the person has used the Paisa app)."
        ),
    ] = None
    """
    Actor ID of the person, if available (if the person has used the Paisa app).
    """

    subtitle: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display subtitle, which may be used in suggestion/autocompletion results. Generally, this will be the Actor's registered Paisa phone number, in unmasked or masked form (e.g. +1 ***-***-1234) depending on visibility rules.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
