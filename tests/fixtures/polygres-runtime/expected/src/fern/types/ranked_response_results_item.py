

import typing

from .context_graph_hybrid_result import ContextGraphHybridResult
from .context_search_result import ContextSearchResult
from .context_text_hybrid_result import ContextTextHybridResult

RankedResponseResultsItem = typing.Union[ContextSearchResult, ContextTextHybridResult, ContextGraphHybridResult]
