Packing counts for 135289467 and a three-parameter family
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice.
The bibliography is in note.tex.

Run python3 check_counts.py with Python 3.9 or later. It counts linear
extensions by summing over available next positions with memoization and
integer arithmetic. It compares the product with all 320 cases obtained
from 0 <= u,v,t <= 3, increasing unused ranks in the middle positions,
and 1 <= j <= 5. It prints the eight counts for 135289467 at overlap three.
The output in UTF-8 with LF line endings has SHA-256
3a7048c8bd0d2579d66be6ac55265c768e17f531567de0f1cca236701d262bba.

The formal statements for the specific pattern are the initial counts and
recurrence in result and the square identity and residual recurrence in
the companion file. The family and moment results have written proofs.
https://github.com/the-omega-institute/trureturing/blob/425d66aa32a00998b2ace6764f3ab1f4656e4747/D5/S3/Combinatorics/Permutation/BlitvicKammounSteingrimsson135289467Product.lean#L569
https://github.com/the-omega-institute/trureturing/blob/425d66aa32a00998b2ace6764f3ab1f4656e4747/D5/S3/Combinatorics/Permutation/BlitvicKammounSteingrimsson135289467Core.lean#L353
