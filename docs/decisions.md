# Decision records

## 1. Split CI into separate unit and API jobs

Date: 30/11/2026 Status: Accepted

### Context

Problem : pytest collected tests/api first (alphabetical order). The first API test needed app_is_up, it couldn't reach the app, and pytest.exit stopped the entire session: not just the API tests, but everything after them, unit tests included. Moving the fixture changed when it triggers, not how much it stops.

### Options considered

| Option                 | How                                                   | With the app down                                  | Trade-off                                   |
| ---------------------- | ----------------------------------------------------- | -------------------------------------------------- | ------------------------------------------- |
| A. Keep `pytest.exit`  | No change                                             | One clean message; nothing else runs in a full run | Simple, but no unit results from a full run |
| B. Fail only API tests | `pytest.fail` instead of `pytest.exit` in the fixture | API tests show ERROR; unit tests still run         | Same error repeated per API test            |
| C. Separate CI jobs    | One job for unit tests, one for API tests             | Unit job green, API job red                        | Clearest signal; one more job in `ci.yml`   |

### Decision

Option C: separate unit and API jobs, so a dead demo turns only the API job red, and we can see it's the environment, not the code.

### Why

If we run app-health-check all the time if the app is down and we just need to check the unit test pipeline will fail for that and pr will never merge in that case so to avoid such kind of issues we have made parallel execution

### Consequences

C changes CI only. Locally, a full python -m pytest --env local with the app down will still stop before the unit tests (pytest.exit). That's acceptable if you're clear on it. Locally, run the folders separately when the app is down: python -m pytest tests/unit.

### Evidence

"PR #1, run #8: unit-tests passed, api-tests failed on the health check."
