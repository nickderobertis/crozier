

import typing

from .create_batch_completions_v1request_content import CreateBatchCompletionsV1RequestContent
from .filtered_chat_completion_v2request import FilteredChatCompletionV2Request
from .filtered_completion_v2request import FilteredCompletionV2Request

CreateBatchCompletionsV2RequestContent = typing.Union[
    CreateBatchCompletionsV1RequestContent,
    typing.List[FilteredCompletionV2Request],
    typing.List[FilteredChatCompletionV2Request],
]
