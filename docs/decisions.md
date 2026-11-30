# Decision records

## 1. Split CI into separate unit and API jobs

Date: 30/11/2026 Status: Accepted

### Context

Problem : pytest collected tests/api first (alphabetical order). The first API test needed app_is_up, it couldn't reach the app, and pytest.exit stopped the entire session: not just the API tests, but everything after them, unit tests included. Moving the fixture changed when it triggers, not how much it stops.

### Options considered

Option How With the app down Trade-off
A. Keep pytest.exit as now One clean message; nothing else runs in a full run. pytest tests/unit alone still works Simple, but a full run gives no unit results
B. Fail only the API tests Replace pytest.exit with pytest.fail(...) in the fixture Every API test shows ERROR with your message; unit tests still run and pass You get N errors repeating one message, but the session finishes and other results stay visible
C. Separate CI jobs A unit job (no app needed) and an api job (needs the demo) The unit job is green, and the API job fails clearly The cleanest signal; one more job in ci.yml

### Decision

We choose Option C Which will not impact unit test cases execution and pipeline will not fail

### Why

If we run app-health-check all the time if the app is down and we just need to check the unit test pipeline will fail for that and pr will never merge in that case so to avoid such kind of issues we have made parallel execution

### Consequences

C changes CI only. Locally, a full python -m pytest --env local with the app down will still stop before the unit tests (pytest.exit). That's acceptable if you're clear on it. Locally, run the folders separately when the app is down: python -m pytest tests/unit.

### Evidence
