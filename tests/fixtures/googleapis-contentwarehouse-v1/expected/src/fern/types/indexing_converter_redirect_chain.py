

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .indexing_converter_redirect_chain_hop import IndexingConverterRedirectChainHop


class IndexingConverterRedirectChain(UniversalBaseModel):
    """
    Redirect_chain is present for redirects, and absent for the final target. It contains the chain from the current hop's target to the final target.
    """

    hop: typing.Optional[typing.List[IndexingConverterRedirectChainHop]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
