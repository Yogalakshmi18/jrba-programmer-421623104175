\# Task 4 – Billing Bug Fix Report



\## Overview



Six bugs were identified and fixed in the starter `billing.py` module. Each bug was investigated, corrected, and verified using test cases. Separate Git commits were created for each fix to maintain a clear development history.



\---



\## Bug 1 – Incorrect Weight Rounding



\*\*Problem:\*\*



The `round\_up\_kg()` function used `int()`, which truncated decimal values instead of rounding them up to the next whole kilogram.



\*\*Example:\*\*



A weight of 1.2 kg was incorrectly converted to 1 kg instead of 2 kg.



\*\*How I found it:\*\*



I checked the weight-rounding behavior using decimal values such as 1.2 kg and 2.5 kg. I noticed that `int()` removed the decimal part instead of rounding the weight upward.



\*\*Fix:\*\*



Replaced `int()` with `math.ceil()` and retained a minimum chargeable weight of 1 kg.



\*\*Verification:\*\*



Tested decimal and whole-number weights using pytest. The test cases confirmed that weights are rounded up correctly.



\*\*Git commit:\*\*



`Fix: round parcel weight up using ceil`



\---



\## Bug 2 – Incorrect Chargeable Weight



\*\*Problem:\*\*



The `chargeable\_weight()` function used `min()` instead of `max()` to compare actual weight and volumetric weight.



\*\*Example:\*\*



When actual weight was 2 kg and volumetric weight was 12 kg, the function incorrectly returned 2 kg instead of 12 kg.



\*\*How I found it:\*\*



I compared actual weight with volumetric weight using the provided test examples. I noticed that the function selected the smaller value instead of the higher chargeable weight.



\*\*Fix:\*\*



Replaced `min()` with `max()` so that the higher value between actual and volumetric weight is selected.



\*\*Verification:\*\*



Tested cases where actual weight was lower than volumetric weight and where actual weight was higher than volumetric weight.



\*\*Git commit:\*\*



`Fix: use maximum chargeable weight`



\---



\## Bug 3 – Comma-Separated Amount Parsing



\*\*Problem:\*\*



The `parse\_amount()` function could not convert currency amounts containing commas into integers.



\*\*Example:\*\*



The input `"Rs 1,250"` raised a `ValueError` because the comma was not removed before integer conversion.



\*\*How I found it:\*\*



I tested currency amounts with and without commas. I found that amounts such as `"Rs 1,250"` caused a `ValueError` because the comma remained in the string.



\*\*Fix:\*\*



Removed the currency label and commas before converting the cleaned amount into an integer.



\*\*Verification:\*\*



Tested the following inputs:

\- `"Rs 1,250"` → 1250

\- `"Rs 500"` → 500

\- `"1,250"` → 1250



All test cases passed.



\*\*Git commit:\*\*



`Fix: parse comma-separated invoice amounts`



\---



\## Bug 4 – Incorrect Discount Slabs



\*\*Problem:\*\*



The `discount\_percent()` function used incorrect comparison conditions and returned incorrect discount percentages.



\*\*Expected discount rules:\*\*



| Monthly Amount | Discount |

|---|---:|

| Rs 20,000 or above | 10% |

| Rs 5,000 or above | 5% |

| Below Rs 5,000 | 0% |



\*\*How I found it:\*\*



I checked amounts below, at, and above the discount thresholds. The returned percentages did not match the expected discount slabs.



\*\*Fix:\*\*



Used inclusive `>=` comparisons and checked the higher discount threshold first. Returned 0 when no discount threshold was met.



\*\*Verification:\*\*



Tested amounts at and around both discount thresholds:

\- Rs 4,999 → 0%

\- Rs 5,000 → 5%

\- Rs 19,999 → 5%

\- Rs 20,000 → 10%

\- Rs 25,000 → 10%



All test cases passed.



\*\*Git commit:\*\*



`Fix: apply inclusive discount slabs`



\---



\## Bug 5 – Mutable Default Argument



\*\*Problem:\*\*



The `add\_line()` function used an empty list as a default argument. Multiple function calls shared the same list, which caused invoice items from different calls to be mixed.



\*\*Example:\*\*



Calling `add\_line()` twice without passing a list caused the second call to reuse the first call's list.



\*\*How I found it:\*\*



I called `add\_line()` multiple times without passing a list. I observed that the second call reused the previous list because the default list was shared between function calls.



\*\*Fix:\*\*



Changed the default argument from an empty list to `None`. A new list is created inside the function whenever no list is supplied.



\*\*Verification:\*\*



Tested two independent function calls and confirmed that each call maintains its own invoice lines.



\*\*Git commit:\*\*



`Fix: avoid mutable default for invoice lines`



\---



\## Bug 6 – First Invoice Line Skipped



\*\*Problem:\*\*



The `invoice\_total()` function started its loop at index 1, which skipped the first invoice line when calculating the subtotal.



\*\*Example:\*\*



For invoice items of Rs 100 and Rs 200, the function incorrectly ignored the first item.



\*\*How I found it:\*\*



I tested an invoice containing multiple items and compared its subtotal with the expected amount. I found that the first invoice item was skipped because the loop started at index 1.



\*\*Fix:\*\*



Changed the loop to iterate directly over every invoice line instead of starting from index 1.



\*\*Verification:\*\*



Tested an invoice containing two items:

\- First item: Rs 100

\- Second item: Rs 200

\- Expected subtotal: Rs 300

\- Discount: Rs 0

\- GST: Rs 54

\- Expected total: Rs 354



The corrected function produced the expected results.



\*\*Git commit:\*\*



`Fix: include first invoice line in subtotal`



\---



\## Testing Summary



| Test Module | Number of Tests |

|---|---:|

| Algorithms | 15 |

| Parcel Models | 19 |

| Billing | 17 |

| VPS / CLI | 8 |

| \*\*Total\*\* | \*\*59\*\* |



\*\*Final test result:\*\* 59 passed, 0 failed.



All automated tests were executed using:



`python -m pytest -v`



The latest changes were pushed to GitHub, and the GitHub Actions workflow showed a successful green status.



\---



\## Conclusion



All six billing bugs in the starter `billing.py` module were identified, corrected, and verified. Each fix was maintained in a separate Git commit to demonstrate the development process. Automated tests were added across algorithms, parcel models, billing, and VPS/CLI functionality. All 59 tests passed locally, and the GitHub Actions workflow completed successfully.

