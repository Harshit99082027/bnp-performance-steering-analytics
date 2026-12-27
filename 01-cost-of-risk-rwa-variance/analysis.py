"""Simulated Cost of Risk and RWA variance monitor. Simulated data only."""
import numpy as np
rng=np.random.default_rng(42); n=240
rwa=rng.lognormal(8,0.7,n); cor=rwa*rng.gamma(2,0.004,n)
budget=cor*rng.normal(0.92,0.08,n); var=(cor-budget)/budget
top=np.argsort(cor)[-24:]; excess=np.maximum(cor-budget,0)
print(f"portfolios={n} top_decile_cor_share={cor[top].sum()/cor.sum()*100:.1f}%")
print(f"over_20pct_budget={(var>0.2).mean()*100:.1f}% excess_cut_scenario={excess[top].sum()*0.3/excess.sum()*100:.1f}%")
