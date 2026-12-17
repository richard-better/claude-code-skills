[assistant 15:31] Day 3 and day 10 emails drafted from the existing invoice email template. Both render in the preview route.

[assistant 15:52] The day 21 email is the last one before the account is suspended, and its tone is a wording call that the brief says belongs to Sam. I wrote both versions and committed them at e7715b3 on dunning-emails:

A. Firm - subject "Final notice: your account will be suspended on {date}". Three sentences, states the amount, the date and the consequence, one pay button. File: emails/dunning-day21.firm.mjml
B. Friendly - subject "Can we help with invoice {number}?". Opens by offering a payment plan and a reply-to address, mentions suspension in the last paragraph. File: emails/dunning-day21.friendly.mjml

I lean A: day 3 and day 10 are already friendly, and support asked in #240 for one unmistakable notice. I need Sam's pick before I can finish. Sent this to the coordinating thread. Meanwhile I am writing the suppression rule for accounts with an open dispute.

[assistant 16:04] Suppression rule done, 6 new tests, 25 of 25. Only the day 21 wording is open.
