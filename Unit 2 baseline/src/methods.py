# methods.py
import numpy as np
import statsmodels.formula.api as smf

def outcome_regression(df):
    # OLS: 自动处理常数项和列名对齐
    or_model = smf.ols('Y ~ A + X', data=df).fit()
    mu1 = or_model.predict(df.assign(A=1))
    mu0 = or_model.predict(df.assign(A=0))
    return np.mean(mu1 - mu0)

def ipw(df):
    # Logit: predict 已是概率，不要再 expit
    ps_model = smf.logit('A ~ X', data=df).fit(disp=False)
    ps = ps_model.predict(df)
    w = df["A"]/ps - (1 - df["A"])/(1 - ps)
    return np.mean(w * df["Y"])

def doubly_robust(df):
    ps = smf.logit('A ~ X', data=df).fit(disp=False).predict(df)
    or_model = smf.ols('Y ~ A + X', data=df).fit()
    mu1 = or_model.predict(df.assign(A=1))
    mu0 = or_model.predict(df.assign(A=0))
    dr = (mu1 - mu0) + (df["A"]/ps)*(df["Y"]-mu1) - ((1-df["A"])/(1-ps))*(df["Y"]-mu0)
    return np.mean(dr)
