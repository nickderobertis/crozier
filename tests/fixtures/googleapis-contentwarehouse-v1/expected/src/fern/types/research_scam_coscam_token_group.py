

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScamCoscamTokenGroup(UniversalBaseModel):
    debug_token_strings: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="debugTokenStrings"),
        pydantic.Field(
            alias="debugTokenStrings",
            description="debug_token_strings - (optional) strings that should be used for human-friendly printing. NOT used by the matching engine!",
        ),
    ] = None
    """
    debug_token_strings - (optional) strings that should be used for human-friendly printing. NOT used by the matching engine!
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    name - the name of the token group.
    """

    tokens: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    tokens - a list of tokens, stored by their Fingerprint2011 hash.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
