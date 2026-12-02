# `unsatisfied-body-example-arguments`

Fern's worked call passes a request body's required fields and nothing else.
Where the body's schema demands more than its required properties, that call
sends a body the API's own schema rejects.

## Measurement

On 2026-12-01 every worked call of the registered goldens was sent from the
generated SDK to a Prism 5.14.2 mock of the golden's document with request
validation on; the pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) writes the
same calls. These were rejected for the shapes this departure covers:

| Golden | Call | Prism's verdict |
| --- | --- | --- |
| cradl | `patch_agents_agent_id(agent_id=…)` | body must NOT have fewer than 1 properties |
| zoonk | `account.update_current_user()` | body must NOT have fewer than 1 properties |
| webflow-v2 | `custom_fonts.update(…)` | body sent with no property, `minProperties: 1` |
| fergus | `users.patch_users_user_id(user_id=…)` | body must NOT have fewer than 1 properties |
| langchain-agent-server | `cancel_runs_post()` | `{}` matches no `oneOf` alternative of `RunsCancel` (`status`, or `thread_id` and `run_ids`) |
| peopledatalabs | `person_search()` | `{}` matches no `oneOf` alternative (`query`, or `sql`) |
| pushboy | `notifications.send_or_schedule_a_notification_to_one_user(…)` | body must have required property `title` (an `anyOf` of `title`, `body` or `silent`) |
| zulip (and its two jentic copies) | `reminders.create_message_reminder()` | Body parameter is required |
| seldon-wrapper | `internal.aggregate2()` | Body parameter is required |
| laposta | `lijst_wijzigen(list_id=…)` | Body parameter is required |
| mnahkies e2e | `post_media_types_x_www_form_urlencoded()` | Body parameter is required |
| malach-it boruta | `identity_consent.record_user_consent(…)` | Body parameter is required |
| get-a-room | `rooms.send_room_message(room_id=…, request={"key": "value"})` | additional property `key`; `text` or `attachment_ids` required |
| ecommerce-ai-skills-runtime | two run-creating calls passing `request={"key": "value"}` | additional property `key`; `workflow` and an `anyOf` arm required |
| zulip (and its two jentic copies) | `navigation_views.edit_navigation_view(fragment=…, request={"key": "value"})` | `is_pinned` or `name` required |

An SDK sends no body for a form none of whose fields is passed, so a
required form of optional fields is refused before its schema is read.

## crozier

crozier's call also passes the fields the schema demands, each written as
that field's own worked value: the first alternative whose required names are
all declared, where the call meets none; then the first other fields, in the
signature's order, until `minProperties` is met; then the first field of a
required form that would otherwise be empty. Where Fern types the body
free-form and passes its `{"key": "value"}` placeholder, crozier passes an
object of the body's required properties and its first alternative's instead,
each valued by its own example where the property's keywords accept it, else
by the value its shape builds. A deprecated field and a form's
file part are never added. `BodyDemands` in `src/example_values.rs` reads the
schema; the rule of the same id in `src/departures.rs` recognises only a call
whose every added argument is a property of a source body that demands one.

`a_body_schema_demanding_more_than_its_required_fields_gets_them_passed` in
`crates/crozier-e2e/tests/e2e/gap_ledger_examples.rs` drives each shape
beside a control body with a required property, whose call is unchanged;
`a_free_form_body_whose_alternatives_require_properties_passes_one` drives
the free-form placeholder beside a free-form body demanding nothing.
