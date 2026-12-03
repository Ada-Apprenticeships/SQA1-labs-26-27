# Quality measurements

| Measure | Draft | Now |
|---|---|---|
| Ruff lint findings | 1 | 0 |
| Files needing reformatting | 8 | 0 |
| Complexity of `book()` (radon cc) | 4 (A) | 4(A) |
| Maintainability index of `bookings.py` (radon mi) | 68.00 | 68.86 |
| Test coverage of `app` | 88% | 89% |
| Mutation score of booking rules | 6/16 | 16/16 |
| Open defect issues | 3 | 2 (1 once PR merges and closes [ompatel-ada/SQA1-labs-26-27#2](https://github.com/ompatel-ada/SQA1-labs-26-27/issues/2)) |

## Interpretation
Lint and formatting issues both fell to zero, while the mutation score jumped from 6/16 to 16/16. That gain matters most because it proves the test suite now catches real faults in the booking logic instead of merely executing lines. Complexity, maintainability, and coverage stayed nearly flat. Even with grade A complexity and 88% coverage, the initial draft still harbored overbooking bugs, SQL injection, broken access control, and XSS flaws. Ultimately, these metrics reflect code structure rather than correctness or security—coverage only confirms a line was reached, not that its outcome was verified. They help track trends over time, but they cannot substitute for code review, focused tests, and security checks.