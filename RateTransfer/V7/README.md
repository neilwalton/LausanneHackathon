# V7 COLT manuscript structural draft

V7 is the current working version based on the provisional COLT-formatted V6
manuscript. V6 remains unchanged as its source predecessor. The COLT 2026
class is retained provisionally; recheck it against the COLT 2027 template
before submission.

The first structural pass gives the paper this reader path: Section 2 develops
the associated-SDE transfer intuition; Section 3 states the rate-transfer
theorem under primitive assumptions and gives a short proof idea; Section 4
collects the applications. Appendix A preserves the abstract transfer theorem,
primitive finite-window verification, technical lemmas, and final deduction.
Other applications and research material remain in the later appendices.

Build from this directory with:

    latexmk -pdf -interaction=nonstopmode main.tex
