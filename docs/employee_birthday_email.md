# Employee Birthday Email

Sends a birthday email to every active employee on their birthday.

- Code: `nmtg/override/employee_birthday.py` (`send_birthday_emails`)
- Schedule: `hooks.py` -> `scheduler_events["cron"]["0 8 * * *"]` (08:00 daily, site timezone)
- Image: `nmtg/public/images/birthday_image.jpeg`
- Tests: `nmtg/tests/test_employee_birthday.py`
- Replaces the Server Script `Employee Birthday Email`. Delete or disable that script manually on each site (no patch does it).

## Who gets an email

An Employee gets one when all of these hold:

1. `status` is `Active`.
2. `date_of_birth` is set and its month and day equal today's.
3. `company_email` is set. Employees without it are skipped silently.

A 29 Feb birthday is wished on 28 Feb in non-leap years. In leap years it is wished on 29 Feb.

## Email content

The subject and body come from the Email Template named **Employee Birthday**. The template is maintained on the site (Email Template list), not in this app. The code does not create or update it.

- Subject and body are rendered with Jinja. The context is the Employee doc (`as_dict()`), so `{{ employee_name }}`, `{{ company }}` and `{{ department }}` all work.
- Both modes work: rich text (`response`) and `Use HTML` (`response_html`).
- The backend appends the birthday image after the template body. Do not add the image to the template, or it will appear twice.
- The image is sent as an inline attachment (`cid:`), not a remote URL. It displays without "load images" and does not depend on the site being publicly reachable.
- Each email is linked to the Employee (`reference_doctype`/`reference_name`) and appears in the Employee's timeline. Sending goes through `nmtg.override.email_utils.send_email` and the site's default outgoing Email Account.

## Changing things

| Change | Where |
|---|---|
| Wording, subject, signature | Email Template `Employee Birthday` on the site |
| Image | Replace `nmtg/public/images/birthday_image.jpeg` (same filename), or change `IMAGE_FILENAME` in `employee_birthday.py` |
| Send time | The cron string in `hooks.py` |
| Template name | `EMAIL_TEMPLATE` in `employee_birthday.py` |

Scheduler changes in `hooks.py` take effect after `bench migrate`.

## Failure handling

- Template missing or image unreadable: one error is logged ("Birthday email setup failed") and nothing is sent.
- A failure for one employee (bad Jinja, mail error) is logged as `Birthday email failed: <EMP-ID>`. The remaining employees are still processed.
- Check **Error Log** for these entries.
- A failed job does not retry the same day. To resend manually: `bench --site <site> execute nmtg.override.employee_birthday.send_birthday_emails`. Running it twice on the same day sends duplicates.

## Deploying

1. Make sure the Email Template `Employee Birthday` exists on the target site.
2. Run `bench migrate` to register the cron.
3. Delete or disable the Server Script `Employee Birthday Email`. While both exist, employees get two emails on their birthday.

## Tests

```bash
bench --site <site> run-tests --app nmtg --module nmtg.tests.test_employee_birthday
```

Covered:

- Birthday matching, including 29 Feb in leap and non-leap years.
- Recipient filtering: not a birthday today, or no company email.
- Subject and body rendering, and the `use_html` template variant.
- Image: the shipped file is a valid JPEG, and `<img embed>` becomes a `cid:` MIME image part.
- Isolation: one employee's failure does not stop the others, and a missing template is logged instead of raised.
- The cron is registered in hooks.

Tests mock the employee query and the mail send, so they need no Employee records or Email Account.
