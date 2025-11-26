# ANALYSIS.md

## 1. Overview
This project reproduces **Bang & Robins (2005)**, which introduced the *Doubly Robust (DR)* estimator for missing data and causal inference.  
We compare three estimators:
- **OR (Outcome Regression)**
- **IPW (Inverse Probability Weighting)**
- **DR (Doubly Robust)**

The simulation tests how each performs when models are correctly or incorrectly specified.

---

## 2. Reproduction Summary
Our results matched the main findings of the paper:

| Scenario | OR | IPW | DR | Comment |
|-----------|----|-----|----|----------|
| Both correct | ✅ Unbiased | ✅ Unbiased | ✅ Unbiased | All consistent |
| Only OR wrong | ❌ Biased | ✅ OK | ✅ OK | DR and IPW correct |
| Only PS wrong | ✅ OK | ❌ Biased | ✅ OK | DR and OR correct |
| Both wrong | ❌ Biased | ❌ Biased | ⚠️ Slight bias | DR closest to truth |

The DR estimator had the **lowest bias and stable MSE**.  
Minor differences with the paper likely come from smaller sample size (n=500) and simplified data generation.

---

## 3. Neutrality of Simulation Design
The setup is fair: each estimator used its own model and had equal information.  
However, the design is **simplified and idealized** — only one covariate X and linear models — which slightly favors regression-based estimators.  
In real data, non-linearities or extreme propensities would make IPW less stable.

---

## 4. Visualization
We recreated bias and MSE plots to compare methods.

![Bias both correct](results/figures/Bias_both_correct.png)
![MSE OR misspecified](results/figures/MSE_OR_misspecified.png)

The DR estimator remains closest to the true effect even when one model is wrong, confirming the “double robustness” property.

---

## 5. Reflections
- The DR estimator performed as expected: small bias, moderate variance.  
- IPW was sometimes unstable due to extreme weights.  
- OR worked only when the regression model was correct.  
- A larger or non-linear DGP would test robustness better.

---

## 6. Conclusion
We successfully reproduced the core idea of Bang & Robins (2005):  
> *The DR estimator stays unbiased if either the OR or PS model is correct.*

The simulation confirms its reliability in simple settings and shows how causal inference methods can remain valid even under partial model misspecification.

---

*Author: Jun Li*  
*Date: October 21, 2025*
