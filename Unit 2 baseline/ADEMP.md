# ADEMP.md

## Aims
The goal of this simulation is to reproduce key results from **Bang & Robins (2005)** on the *Doubly Robust (DR)* estimator.  
We aim to compare three estimators — **Outcome Regression (OR)**, **Inverse Probability Weighting (IPW)**, and **Doubly Robust (DR)** —  
to verify the “double robustness” property: DR remains unbiased if either the outcome model or the propensity score model is correctly specified.

---

## Data-generating mechanisms
We simulate a simple causal model with one covariate \(X\):

\[
X \sim N(0,1), \quad
A \sim \mathrm{Bernoulli}(\mathrm{logit}^{-1}(-0.5 + X)), \quad
Y = 2A + X + \epsilon, \ \epsilon \sim N(0,1)
\]

Three scenarios are tested:
1. **both_correct:** both OR and PS models are correctly specified  
2. **OR_misspecified:** outcome model is misspecified (replace \(X\) with sign(X))  
3. **PS_misspecified:** propensity model is misspecified (use nonlinear link or altered coefficients)

Each simulation uses `n = 500` and repeats `500` times per scenario.

---

## Estimands
The target parameter is the **Average Treatment Effect (ATE):**

\[
\psi = E[Y(1) - Y(0)] = 2
\]

---

## Methods
- **Outcome Regression (OR):** Fit OLS model \(E[Y|A,X]\); estimate \(\hat\psi_{OR} = E[\hat m_1(X) - \hat m_0(X)]\)
- **Inverse Probability Weighting (IPW):** Fit logistic model \(P(A=1|X)\); weight by inverse probabilities
- **Doubly Robust (DR):** Combine both models:

\[
\hat\psi_{DR} = E\Big[\hat m_1(X) - \hat m_0(X)
+ \frac{A(Y-\hat m_1)}{\hat\pi(X)}
- \frac{(1-A)(Y-\hat m_0)}{1-\hat\pi(X)}\Big]
\]

---

## Performance measures
We evaluate estimator performance using:
- **Bias:** \(\bar{\psi} - \psi\)
- **Mean Squared Error (MSE):** \(E[(\hat\psi - \psi)^2]\)
- **Standard Error (SE):** empirical standard deviation
- **Coverage:** proportion of 95% confidence intervals containing \(\psi\)

---

## Summary Table

| Scenario | OR Model | PS Model | Expected Result |
|-----------|-----------|-----------|----------------|
| both_correct | Correct | Correct | All unbiased |
| OR_misspecified | Wrong | Correct | DR & IPW unbiased |
| PS_misspecified | Correct | Wrong | DR & OR unbiased |
| both_wrong | Wrong | Wrong | All biased (DR smallest bias) |

---

*Author: Jun Li*  
*Date: October 21, 2025*
