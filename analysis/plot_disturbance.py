from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
csv_path = BASE_DIR / 'data' / 'disturbance_rpm_log_300.csv'
out_path = BASE_DIR / 'docs' / 'assets' / 'gambar_3_7_disturbance_rejection.jpg'

if not csv_path.exists():
    raise FileNotFoundError(
        f"File {csv_path} tidak ditemukan. Repositori ini menggunakan .gitkeep "
        "tanpa dump mentah; gunakan aset PNG di docs/assets/ untuk reproduksi."
    )

df = pd.read_csv(csv_path)
rpm_log = df['rpm'].to_numpy(dtype=float)

dt = 0.01
sp = 150.0
t = np.arange(len(rpm_log)) * dt

idx_min = int(np.argmin(rpm_log))
t_rec = 1.66
rec_time = t_rec - t[idx_min]

fig, ax = plt.subplots(figsize=(8.5, 4.6))
ax.plot(t, rpm_log, linewidth=1.6, label='Kecepatan Aktual (RPM)')
ax.axhline(sp, color='k', linestyle='--', linewidth=1.2, label='Setpoint (150 RPM)')
ax.axhspan(sp * 0.9, sp * 1.1, color='gray', alpha=0.14, label='Pita ±10% (135–165 RPM)')
ax.scatter(
    [t[idx_min]],
    [rpm_log[idx_min]],
    color='r',
    zorder=5,
    label=f'Drop Maks: {rpm_log[idx_min]:.0f} RPM (t={t[idx_min]:.2f} s)',
)
ax.axvline(t_rec, color='g', linestyle=':', linewidth=1.5, label=f'Pulih (t={t_rec:.2f} s, Δt={rec_time:.2f} s)')

ax.set_title('Respons Sistem PID Optimal terhadap Gangguan Mekanik')
ax.set_xlabel('Waktu (detik)')
ax.set_ylabel('Kecepatan Aktual (RPM)')
ax.set_xlim(0, t[-1])
ax.set_ylim(-10, 210)
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.18), ncol=3, frameon=True)

out_path.parent.mkdir(parents=True, exist_ok=True)
plt.tight_layout()
plt.savefig(out_path, dpi=300, bbox_inches='tight')
plt.show()