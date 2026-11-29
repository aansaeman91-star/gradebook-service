# Lab 06 - Debugging Notes

| Bug | Cause | Fix | Test |
|---|---|---|---|
| A - Trailing slash | To be investigated | To be fixed | Regression test pending |
| B - Duplicate assessment | To be investigated | To be fixed | Regression test pending |
| C - Wrong file upload | To be investigated | To be fixed | Regression test pending |

Bug	Cause	Fix	Test
B	Assessment was added to state before saving. If saving failed, it remained in state.	Roll back the assessment when saving fails.	test_failed_save_leaves_no_trace
