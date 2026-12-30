# Kendali Kecepatan Motor DC JGA25-370 (PID Digital — STM32F401CCUx)

Repositori kode program, skrip analisis, dan artefak pengujian Tugas Besar **Sistem Kendali dan Mekanika (ACK3AAB3)** — Kelompok 1 (TK-48-06), berjudul *"Rancang Bangun Sistem Kendali Kecepatan Motor DC pada Mesin Pengaduk Otomatis Menggunakan PID Digital dengan Umpan Balik Rotary Encoder"*.

## Ringkasan Hardware & Parameter PID
- **Mikrokontroler:** STM32F401CCUx Black Pill (ARM Cortex-M4, 84 MHz, logika 3,3 V)
- **Motor DC Gearbox:** JGA25-370 (12 V, 370 RPM *no-load*)
- **Driver Motor:** L298N (*Dual H-Bridge*) — `ENA` (`PA8`/`TIM1_CH1`, PWM 1 kHz, period 999), arah `IN1` (`PB12`), `IN2` (`PB13`)
- **Sensor Feedback:** *Quadrature Encoder* 2-Channel via `TIM2` (**582 CPR**; kuantisasi ~10,31 RPM/pulsa pada $T_a = 10\text{ ms}$)
- **Periode Sampling:** $T_a = 10\text{ ms}$ (100 Hz), buffer `rpm_log[300]` (durasi 3,00 s)
- **Gain PID Optimal:** `Kp = 0.01`, `Ki = 0.05`, `Kd = 0.0001`
- **Setpoint Uji:** `150 RPM`

## Ringkasan Hasil Pengujian Hardware
- **Uji Konsistensi / Repeatability ($N = 5$):**
  - *Steady-state error* ($e_{ss}$): rata-rata **0,11%** ($s = 0{,}00\%$), $y_{ss}$ berkisar 149,83–150,17 RPM
  - *Maximum overshoot* ($M_p$): rata-rata **4,47%** ($s = 3{,}08\%$)
  - *Settling time* ($t_s$): terbaca `0,00 s` karena perekaman *dump* dilakukan saat *running-state* (bukan *cold-start* dari 0 RPM)
- **Uji Ketahanan Gangguan (*Disturbance Rejection*):**
  - Gangguan: poros ditahan manual hingga **0 RPM** pada $t = 1{,}03\text{ s}$, lalu dilepas
  - Waktu pemulihan (*recovery time*): **0,63 detik** (kembali bertahan di pita $\pm 10\%$ pada $t = 1{,}66\text{ s}$)
  - Kondisi akhir: rata-rata 30 sampel terakhir kembali ke **150,17 RPM**