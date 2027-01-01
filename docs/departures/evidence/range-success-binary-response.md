# `range-success-binary-response`

**Kind:** `fern-defect`. An operation whose only success response is the range
`2XX`, answering a binary body: Fern's method discards the body.

## The input

Ballerina's Microsoft Teams connector document (sha256 prefix `10102c34`), whose
operations declare their successes as `2XX`. Under that range
`application/json` appears 80 times, and the certified pair types each such
method by its JSON schema. Six operations answer `application/octet-stream`
(`GET /teams/{team-id}/channels/{channel-id}/filesFolder/content` among them),
each with a `format: binary` string.

## Fern's output

The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) writes
`get_channel_files_folder_content` returning `HttpResponse[None]`, with
`return HttpResponse(response=_response, data=None)` for every success. Declared
under `200`, the same body gives the streaming method crozier writes in both
places.

## The file cannot be read

Calling the method in each tree through an `httpx.MockTransport` answering `200`
with the bytes `file bytes` (pydantic 2.14):

```text
fern     client.teams_channel.get_channel_files_folder_content(...)  None
crozier  b"".join(client.teams_channel.get_channel_files_folder_content(...))  b'file bytes'
```

Fern's package does not import on its own, for a separate defect
(`recursive-alias-named-type`), so its row was run with crozier's four files for
that departure in place; `teams_channel` is Fern's.

## The parity rule

The rule applies only to methods whose operation, in the source document,
answers a binary body and declares `2XX` and no other success. It rewrites
crozier's streaming signature, return documentation and body into the
discarding ones and accepts the method only where the result is Fern's, token
for token; the `reference.md` heading's return type and `raw_client.py`'s
`contextlib` import follow from it. A method under `200`, or one whose
arguments, path or error handling differ, stays unmatched.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:10102c34e06b/range-success-binary-response`.
