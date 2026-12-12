

\# Task 4 – Billing Bug Fix Report



\## Overview

Six bugs were identified and fixed in the starter billing.py module. Each bug was tested before and after applying the correction. Separate Git commits were created for each fix.



\## Bug 1 – Incorrect Weight Rounding



\*\*Problem:\*\* The round\_up\_kg() function used int(), which truncated decimal values instead of rounding them up.



\*\*Example:\*\* 1.2 kg was incorrectly converted to 1 kg instead of 2 kg.



\*\*Fix:\*\* Replaced int() with math.ceil() and retained a minimum chargeable weight of 1 kg.



\*\*Verification:\*\* Tested decimal and whole-number weights using pytest.



\## Bug 2 – Incorrect Chargeable Weight



\*\*Problem:\*\* The chargeable\_weight() function used min() instead of max() to compare actual and volumetric weight.



\*\*Example:\*\* Actual weight of 2 kg and volumetric weight of 12 kg incorrectly returned 2 kg.



\*\*Fix:\*\* Replaced min() with max().



\*\*Verification:\*\* Tested cases where actual weight was both lower and higher than volumetric weight.



\## Bug 3 – Comma-Separated Amount Parsing



\*\*Problem:\*\* The parse\_amount() function could not convert amounts containing commas.



\*\*Example:\*\* "Rs 1,250" raised a ValueError.



\*\*Fix:\*\* Removed the currency label and commas before converting the amount into an integer.



\*\*Verification:\*\* Tested "Rs 1,250", "Rs 500", and "1,250".



\## Bug 4 – Incorrect Discount Slabs



\*\*Problem:\*\* The discount\_percent() function used incorrect comparison conditions and returned incorrect discount percentages.



\*\*Expected rules:\*\*

\- ₹20,000 or above: 10%

\- ₹5,000 or above: 5%

\- Below ₹5,000: 0%



\*\*Fix:\*\* Used inclusive >= comparisons and returned 0 when no discount threshold was met.



\*\*Verification:\*\* Tested amounts at and around both discount thresholds.



\## Bug 5 – Mutable Default Argument



\*\*Problem:\*\* The add\_line() function used an empty list as a default argument. Multiple function calls shared the same list.



\*\*Fix:\*\* Changed the default argument to None and created a new list whenever no list was supplied.



\*\*Verification:\*\* Tested two independent calls to ensure their invoice lines were stored separately.



\## Bug 6 – First Invoice Line Skipped



\*\*Problem:\*\* The invoice\_total() function started its loop at index 1, skipping the first invoice line when calculating the subtotal.



\*\*Fix:\*\* Changed the loop to iterate directly over every invoice line.



\*\*Verification:\*\* Tested an invoice containing two items with amounts of ₹100 and ₹200. Verified subtotal ₹300, GST ₹54, and total ₹354.



\## Conclusion



All six billing bugs were corrected and verified using automated pytest tests. Each fix was committed separately to Git to maintain a clear development history.



