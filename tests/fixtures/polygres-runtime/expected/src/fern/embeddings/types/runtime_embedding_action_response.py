

import typing

from ...types.embedding_chunking_recovery import EmbeddingChunkingRecovery
from ...types.embedding_configuration import EmbeddingConfiguration

RuntimeEmbeddingActionResponse = typing.Union[EmbeddingConfiguration, EmbeddingChunkingRecovery]
