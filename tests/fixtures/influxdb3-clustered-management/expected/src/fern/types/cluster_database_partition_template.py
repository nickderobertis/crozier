

import typing

from .cluster_database_partition_template_part import ClusterDatabasePartitionTemplatePart

ClusterDatabasePartitionTemplate = typing.List[ClusterDatabasePartitionTemplatePart]
"""
A template for partitioning a cluster database.

Each template part is evaluated in sequence, concatinating the final
partition key from the output of each part, delimited by the partition
key delimiter `|`.

For example, using the partition template below:

```json
[
  {
    "type": "time",
    "value": "%Y"
  },
  {
    "type": "tag",
    "value": "bananas"
  },
  {
    "type": "tag",
    "value": "plátanos"
  },
  {
    "type": "bucket",
    "value": {
      "tagName": "c",
      "numberOfBuckets": 10
    }
  }
]
```

The following partition keys are derived:

  * `time=2023-01-01, a=bananas, b=plátanos, c=ananas`   -> `2023|bananas|plátanos|5`
  * `time=2023-01-01, b=plátanos`                        -> `2023|!|plátanos|!`
  * `time=2023-01-01, another=cat, b=plátanos`           -> `2023|!|plátanos|!`
  * `time=2023-01-01`                                    -> `2023|!|!|!`
  * `time=2023-01-01, a=cat|dog, b=!, c=!`               -> `2023|cat%7Cdog|%21|8`
  * `time=2023-01-01, a=%50, c=%50`                      -> `2023|%2550|!|9`
  * `time=2023-01-01, a=, c=`                            -> `2023|^|!|0`
  * `time=2023-01-01, a=<long string>`                   -> `2023|<long string>#|!|!`
  * `time=2023-01-01, c=<long string>`                   -> `2023|!|!|<bucket ID for untruncated long string>`

When using the default partitioning template (YYYY-MM-DD) there is no
encoding necessary, as the derived partition key contains a single part, and
no reserved characters. [`TemplatePart::Bucket`] parts by definition will
always be within the part length limit and contain no restricted characters
so are also not percent-encoded and/or truncated.
"""
