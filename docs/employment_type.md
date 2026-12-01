# Employment Type (Job Applicant -> Employee) and Employee "Actions" menu

## What it does

1. **Job Applicant** has an `Employment Type` field (Link to `Employment Type`: Full-time, Intern, Contract, ...).
2. When an Employee is created through Employee Onboarding, the applicant's Employment Type is carried over to the Employee automatically.
3. On the **Employee** form, an **Actions** dropdown appears when `Employment Type = Intern`. It contains **Send Internship Policy**.

## Where things live

| Piece | Location |
|---|---|
| Job Applicant field | `nmtg/nmtg/custom/job_applicant.json` (custom field, synced on `bench migrate`) |
| Joinee field `employment_type` and link `employee_onboarding` | `nmtg/nmtg/doctype/new_employee_joinee/new_employee_joinee.json` |
| Copy logic | `nmtg/nmtg/doctype/new_employee_joinee/new_employee_joinee.py` |
| Employee hook | `hooks.py` -> `doc_events["Employee"]["before_insert"]` |
| Actions button | `nmtg/public/js/employee.js` |
| Tests | `nmtg/tests/test_employment_type.py` |

The Employee `employment_type` field already existed on the site and is not redefined here.

## How the value flows

```mermaid
flowchart LR
  JA[Job Applicant<br/>employment_type] -->|Employee Onboarding submitted| NEJ[New Employee Joinee<br/>employment_type]
  NEJ -->|Create Employee: make_employee| EMP[Employee<br/>employment_type]
  JA -.->|fallback: Employee.before_insert<br/>when job_applicant is set and type is empty| EMP
```

- **Onboarding submit** (`create_new_employee_joinee`): copies the type from the Job Applicant onto the New Employee Joinee. This is also where the joinee is linked back to the onboarding through `employee_onboarding`.
- **Create Employee** (`make_employee`): carries the joinee's type to the Employee.
- **Fallback** (`set_employment_type_from_job_applicant`): runs on every Employee `before_insert`. If the Employee has a `job_applicant` and no Employment Type, the applicant's type is filled in. It never overwrites a value that is already set. This covers Employees created without a joinee.
- If the applicant has no Employment Type, nothing is set. HR can still pick one on the Employee.

Changing the Employment Type on a Job Applicant afterwards does not update Employees that already exist.

## Actions menu on Employee

- Visible only on a saved Employee whose `Employment Type` is `Intern`. Changing the field on the form shows or hides it straight away.
- **Send Internship Policy** currently does nothing. The Internship Policy email template does not exist yet. Add the send logic in `set_actions_menu` in `employee.js` and a whitelisted method in the backend. Reuse `nmtg.override.email_utils.send_email`. The birthday email in `nmtg/override/employee_birthday.py` is a working example of template-based mail.
- The menu has no other entries, and Frappe cannot show an empty dropdown. That is why it is hidden for non-interns.

## Deploying

1. `bench migrate` creates the Job Applicant field and the two joinee fields.
2. Make sure the Employment Type `Intern` exists. The button matches the exact name `Intern`.

## Tests

```bash
bench --site <site> run-tests --app nmtg --module nmtg.tests.test_employment_type
```

Covered:

- The fields exist with the right type and options, and an unknown Employment Type is rejected on the Job Applicant.
- Employee Onboarding submit copies the type to the joinee, and an empty applicant type stays empty.
- Joinee to Employee carries the type, and different applicant types are respected.
- The fallback fills a missing type, never overwrites an existing one, ignores Employees with no applicant, and is registered in `hooks.py`.
- The button script is loaded for Employee, is Intern-only, and makes no server call yet.

The button's visibility in the browser is not covered by an automated test. Check it by hand: open an Employee, set Employment Type to Intern, and look for Actions > Send Internship Policy.
