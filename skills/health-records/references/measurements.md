# Naming measurements that are not lab tests

Vital signs, function tests and scans get rows like lab results, with an empty `specimen`. Their
canonical name says everything that changes what the number means, so one name is one trend:

- **When, relative to a treatment:** the plain name is the baseline; a value after a
  bronchodilator or other challenge adds it: `FEV1 post-bronchodilator`.
- **Measured or relative to predicted:** the measured value takes the plain name, a printed
  percent of predicted is `FEV1 % predicted`, and the predicted value itself gets no row.
- **Where:** the body part measured, as the report scopes it (`BMD lumbar spine` for L1-L4), with
  its side whenever stated (`BMD total hip left`); a blood pressure cuff's arm goes in `note`.
- **What, not the vendor's label:** name the quantity itself. MEF25 is `FEF75`; fat as a share
  of total mass is `Body fat %`, of soft tissue `Tissue fat %`.

Audiometry names ear and frequency.
