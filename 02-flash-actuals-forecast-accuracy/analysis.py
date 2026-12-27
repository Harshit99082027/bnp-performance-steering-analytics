"""Simulated Flash vs Actuals forecast accuracy. Simulated data only."""
import numpy as np
rng=np.random.default_rng(42)
# consume same draws as project 1 for reproducibility of reported run
_=[rng.lognormal(8,0.7,240),rng.gamma(2,0.004,240),rng.normal(0.92,0.08,240)]
actual=rng.lognormal(5,0.5,(36,18)); flash=actual*rng.normal(1.03,0.06,(36,18))
err=np.abs(flash-actual)/actual
flash2=actual*rng.normal(1.005,0.04,(36,18)); err2=np.abs(flash2-actual)/actual
print(f"obs={actual.size} mape={err.mean()*100:.1f}% bias={((flash-actual)/actual).mean()*100:.1f}% within5={(err<0.05).mean()*100:.1f}%")
print(f"corrected_mape={err2.mean()*100:.1f}% corrected_within5={(err2<0.05).mean()*100:.1f}%")
