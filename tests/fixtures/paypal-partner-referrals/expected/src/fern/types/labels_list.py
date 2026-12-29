

import typing

from .labels import Labels

LabelsList = typing.List[Labels]
"""
The document labels. A document could be classfied to multiple categories. For example, a bill document can be classfified as `BILL DOCUMENT` and `UTILITY DOCUMENT`.
"""
