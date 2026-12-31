"""Regenerate the synthetic activity CSV used in this project."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
activity_groups = [
    (58, 2500, 16, 700, 7),
    (112, 7600, 58, 1400, 16),
    (55, 13500, 111, 1750, 24),
]
rows = []
for count, steps_mean, minutes_mean, steps_spread, minutes_spread in activity_groups:
    shared_variation = rng.normal(0, 1, count)
    steps = steps_mean + steps_spread * (0.55 * shared_variation + 0.84 * rng.normal(0, 1, count))
    active_minutes = minutes_mean + minutes_spread * (0.50 * shared_variation + 0.866 * rng.normal(0, 1, count))
    rows.extend(zip(steps, active_minutes))

values = np.asarray(rows, dtype=float)
values[:, 0] = np.clip(values[:, 0], 500, 20000)
values[:, 1] = np.clip(values[:, 1], 2, 180)

df = pd.DataFrame(values, columns=['avg_daily_steps', 'active_minutes_per_day'])
df['avg_daily_steps'] = df['avg_daily_steps'].round().astype(int)
df['active_minutes_per_day'] = df['active_minutes_per_day'].round(1)
df.insert(0, 'participant_id', np.arange(1, len(df) + 1))

output_path = Path(__file__).resolve().parent / 'fitness_activity_data.csv'
df.to_csv(output_path, index=False)
print(f'Saved {len(df)} rows to {output_path.name}')
