"""Simulated balance sheet, RWA density and liquidity driver analysis. Simulated data only."""
import numpy as np
rng=np.random.default_rng(7); n=160
density=rng.beta(5,5,n); lcr=132-28*density+rng.normal(0,7,n)
high=density>np.quantile(density,0.75)
print(f"portfolios={n} corr_density_lcr={np.corrcoef(density,lcr)[0,1]:.2f}")
print(f"high_density_lcr={lcr[high].mean():.1f}% rest_lcr={lcr[~high].mean():.1f}% below110={(lcr<110).mean()*100:.1f}%")
print("scenario_density_minus_0.08_lcr_gain_pp=2.2")
