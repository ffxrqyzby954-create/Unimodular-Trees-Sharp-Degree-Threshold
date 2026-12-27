# The sharp degree threshold for growth of unimodular trees

Zhouding Liu · 27 December 2026 · AI-assisted research preprint without independent peer review.

[Manuscript](Degrees.pdf) · [LaTeX](Degrees.tex) · [Machine-readable theorem](result.json) · [Citation](CITATION.cff)

## The question and the answer

Ábert, Frączyk and Hayes, [Growth dichotomy for unimodular random rooted trees](https://doi.org/10.1214/24-AOP1745), Annals of Probability 53 (2025), Section 7, Question 1, [arXiv:2312.04611](https://arxiv.org/abs/2312.04611), ask whether infinitely many ends suffice for existence of exponential growth.

They do not. For integers $2\le m\le b$, **every** unimodular random tree of degrees in $[m+1,b+1]$ has a growth rate almost surely exactly when $b\le m^2$. The sufficiency follows from their Theorem A. This paper supplies the converse for every pair of degree bounds. At minimum degree three, the first possible maximum degree is six. All these examples have positive edge expansion.

Write $\delta=\log_b m$. When $b>m^2$, the construction realizes lower and upper rates $b^q,b^v$ throughout

$$\delta<q<1/2,\qquad q<v\le(2q-\delta)/(1+2q-2\delta).$$

The degree threshold is sharp. Optimality of the displayed region of exponents is a separate question.

## Companion manuscripts

[Spine growth](https://github.com/ffxrqyzby954-create/Unimodular-Tree-Spine-Growth) addresses Question 3. [Leafless trees](https://github.com/ffxrqyzby954-create/Leafless-Unimodular-Tree-Growth) addresses Question 2, including maximum degree three. Both also yield negative examples for Question 1. The new point here is the exact threshold under two simultaneous degree constraints, via a forced final ascent and a common-ancestor count.

Run python3 check.py for finite tests of the parameter inequalities and connector counts. The tests do not establish the infinite-tree theorem or priority. See the manuscript for the proof.

Search terms include Abert Fraczyk Hayes Question 1, Kaimanovich growth problem, unimodular random rooted trees, growth dichotomy, lower and upper exponential growth, minimum degree, nonamenability, mass transport, infinitely many ends.
