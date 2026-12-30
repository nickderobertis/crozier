

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LeadCreatedEventDataCustomerLink(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique ID of the short link.
    """

    domain: str = pydantic.Field()
    """
    The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).
    """

    key: str = pydantic.Field()
    """
    The short link slug. If not provided, a random 7-character slug will be generated.
    """

    short_link: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="shortLink"),
        pydantic.Field(
            alias="shortLink",
            description="The full URL of the short link, including the https protocol (e.g. `https://dub.sh/try`).",
        ),
    ]
    """
    The full URL of the short link, including the https protocol (e.g. `https://dub.sh/try`).
    """

    program_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="programId"),
        pydantic.Field(alias="programId", description="The ID of the program the short link is associated with."),
    ] = None
    """
    The ID of the program the short link is associated with.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
