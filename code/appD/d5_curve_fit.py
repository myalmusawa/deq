from scipy.optimize import curve_fit
def model(t, T0, k):              # the variable first, then the parameters
    return 24 + (T0 - 24) * np.exp(-k * t)
p, cov = curve_fit(model, t_data, T_data, p0=[85, 0.05])
err = np.sqrt(np.diag(cov))       # standard errors (Section 4.5)
