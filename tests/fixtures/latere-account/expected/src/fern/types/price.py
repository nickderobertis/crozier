

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Price(UniversalBaseModel):
    """
    A model's price per `per` tokens.
    """

    cache_write: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cacheWrite"),
        pydantic.Field(
            alias="cacheWrite",
            description="The price of writing `per` tokens to the cache, where the model states one.",
        ),
    ] = None
    """
    The price of writing `per` tokens to the cache, where the model states one.
    """

    cached_input: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cachedInput"),
        pydantic.Field(
            alias="cachedInput", description="The price of `per` cached input tokens, where the model states one."
        ),
    ] = None
    """
    The price of `per` cached input tokens, where the model states one.
    """

    currency: str
    input: str = pydantic.Field()
    """
    The price of `per` input tokens, a decimal string.
    """

    output: str = pydantic.Field()
    """
    The price of `per` output tokens, a decimal string.
    """

    per: int = pydantic.Field()
    """
    The tokens each price is for.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
