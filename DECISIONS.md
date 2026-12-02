# Decisions

- Used the existing branch at `2edf37e`, which matched the local `origin/master` ref. The audit records `bf072fe`. The reported fixture failure reproduced on the supplied base.
- Changed the ANSC 687 expected operator to AND for MBBE 402 and MBBE 402L. The existing prerequisite golden file contains no other slash-separated cases.
- Used small, browser-shaped HTML fixtures with course values from the checked-in catalog. Golden assertions now run from the fixtures on every checkout. Optional local captures still run through the coverage and required-field checks.
- Documented the analyzer URL that exists on the supplied base. The audit's rooms tab belongs to the owner's in-progress work.
- Scoped the work to the three audit bugs. The pre-commit audit and prerequisite explanation were listed separately as features.
