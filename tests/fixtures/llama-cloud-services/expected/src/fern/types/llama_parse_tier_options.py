

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_parse_agentic_options import LlamaParseAgenticOptions
from .llama_parse_fast_options import LlamaParseFastOptions
from .llama_parse_tier_options_version import LlamaParseTierOptionsVersion
from .tier_name import TierName


class LlamaParseTierOptions(UniversalBaseModel):
    """
    Base configuration for tier-based parsing.
    """

    tier: TierName = pydantic.Field()
    """
    The parsing tier to use
    """

    version: typing.Optional[LlamaParseTierOptionsVersion] = pydantic.Field(default=None)
    """
    Version of the tier configuration
    """

    fast_options: typing.Optional[LlamaParseFastOptions] = pydantic.Field(default=None)
    """
    Options for fast tier parsing
    """

    agentic_options: typing.Optional[LlamaParseAgenticOptions] = pydantic.Field(default=None)
    """
    Options for agentic tier parsing
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
