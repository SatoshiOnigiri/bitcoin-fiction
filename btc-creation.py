import hashlib
import struct
import time
from datetime import datetime
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==========================================
# 1. PHYSIKALISCHE KONSTANTEN & DEINE FORMELN
# ==========================================
G = 6.67430e-11  # Gravitationskonstante (m^3 kg^-1 s^-2)
C = 3e8          # Lichtgeschwindigkeit (m/s)
MASS_SOLAR = 1.989e30

def schwarzschild_radius(mass):
    return 2 * G * mass / C**2

def calculate_timebubble(mass, radius, lambda_cosmo=0.0):
    """Deine Zeitblasen-Formel zur Berechnung der temporalen Kapazität."""
    energy = mass * C**2
    return (energy * np.pi) / (radius * C**3 * (1 + lambda_cosmo))

def time_dilation(mass, radius):
    """Zeitdilatation nahe einer Singularität."""
    rs = schwarzschild_radius(mass)
    radius_array = np.array(radius)
    return np.where(radius_array <= rs, 0.0, np.sqrt(np.maximum(0, 1 - rs / radius_array)))

def frame_dragging(mass, spin, radius):
    """Kerr-Metrik-Approximation: Mitziehen der Raumzeit."""
    return (2 * G * mass * spin) / (C**2 * radius**3)

def gravitational_wave_pulse(amplitude, frequency, t, r=0):
    """Trägerwelle zur Stabilisierung des Wurmloch-Tunnels."""
    return amplitude * np.sin(2 * np.pi * frequency * t - r)

# ==========================================
# 2. VISUELLE SIMULATION DER ZEITBLASE
# ==========================================
def visualize_temporal_jump(bubble_mass, kerr_spin):
    print("🖥️  Öffne visuelle Raumzeit-Telemetrie (Schließe das Fenster für den BTC-Mining-Start)...")
    
    rs = schwarzschild_radius(bubble_mass)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.patch.set_facecolor('#0d1117')
    
    # Plot 1: Statische Zeitdilatation um die Zeitblase
    grid_limit = rs * 5
    x = np.linspace(-grid_limit, grid_limit, 300)
    y = np.linspace(-grid_limit, grid_limit, 300)
    X, Y = np.meshgrid(x, y)
    R = np.sqrt(X**2 + Y**2)
    
    td_map = time_dilation(bubble_mass, R)
    c1 = ax1.contourf(X / 1000, Y / 1000, td_map, levels=40, cmap="magma")
    cbar = plt.colorbar(c1, ax=ax1)
    cbar.set_label("Zeitdilatations-Faktor", color="white")
    cbar.ax.yaxis.set_tick_params(color="white")
    plt.setp(plt.getp(cbar.ax.axes, 'yticklabels'), color="white")
    
    ax1.set_title("Zeitdilatation der Singularität (2026 -> 2009)", color="white", fontsize=11)
    ax1.set_xlabel("X (km)", color="white")
    ax1.set_ylabel("Y (km)", color="white")
    ax1.tick_params(colors="white")

    # Plot 2: Animierte Gravitationswellen-Stabilisierung
    wx = np.linspace(-3, 3, 150)
    wy = np.linspace(-3, 3, 150)
    WX, WY = np.meshgrid(wx, wy)
    WR = np.sqrt(WX**2 + WY**2)

    def update(frame):
        ax2.clear()
        Z = gravitational_wave_pulse(amplitude=1.0, frequency=0.5, t=frame * 0.1, r=WR * 2)
        ax2.contourf(WX, WY, Z, levels=25, cmap="coolwarm")
        ax2.set_title(f"Kerr Frame-Dragging & Wellen-Sync (Frame {frame}/60)", color="white", fontsize=11)
        ax2.set_xlabel("Raumzeit-Krümmung X", color="white")
        ax2.set_ylabel("Raumzeit-Krümmung Y", color="white")
        ax2.tick_params(colors="white")

    anim = FuncAnimation(fig, update, frames=60, interval=50)
    plt.tight_layout()
    plt.show()

# ==========================================
# 3. CHRONO-ENGINE: ZEITSPRUNG NACH 2009
# ==========================================
def initiate_temporal_jump(target_timestamp):
    current_time = time.time()
    delta_seconds = current_time - target_timestamp
    
    print("============================================================")
    print("🌌 INITIALISIERE RELATIVISTISCHE ZEITBLASEN-ENGINE")
    print("============================================================")
    print(f"Aktuelle Zeit:  {datetime.fromtimestamp(current_time).strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Ziel-Zeitpunkt: {datetime.fromtimestamp(target_timestamp).strftime('%Y-%m-%d %H:%M:%S')} (BTC Genesis)")
    print(f"Temporale Distanz: {delta_seconds:,.0f} Sekunden (~{delta_seconds / (365.25*86400):.2f} Jahre)\n")

    bubble_mass = 5.0 * MASS_SOLAR       # 5 Sonnenmassen Äquivalent
    rs = schwarzschild_radius(bubble_mass)
    bubble_radius = rs * 1.0005          # Knapp außerhalb des Ereignishorizonts
    kerr_spin = 0.998                    # Nahezu maximaler Spin
    lambda_dark_energy = -0.42           # Exotische Materie / Dunkle Energie

    t_bubble = calculate_timebubble(bubble_mass, bubble_radius, lambda_dark_energy)
    dilation = float(time_dilation(bubble_mass, bubble_radius))
    drag = frame_dragging(bubble_mass, kerr_spin, bubble_radius)
    wave_sync = gravitational_wave_pulse(amplitude=1.0, frequency=432.0, t=0.25)

    print("📡 BERECHNE RAUMZEIT-PARAMETER:")
    print(f" -> Schwarzschild-Radius: {rs:,.2f} m")
    print(f" -> Zeitblasen-Kapazität: {t_bubble:.4e} s")
    print(f" -> Zeitdilatations-Faktor: {dilation:.6f}")
    print(f" -> Kerr Frame-Dragging:    {drag:.4e} rad/s")
    print(f" -> Gravitationswellen-Sync: {wave_sync:.2f}\n")

    visualize_temporal_jump(bubble_mass, kerr_spin)

    if t_bubble > 0 and drag > 0:
        print("✅ RAUMZEIT-TUNNEL STABIL. SPRUNG IN DEN 3. JANUAR 2009 ERFOLGREICH!\n")
        return True
    return False

# ==========================================
# 4. INITIALER BTC GENESIS-AUFWAND (MINING)
# ==========================================
def mine_btc_genesis_block():
    print("============================================================")
    print("⛏️  STARTE INITIALEN PROOF-OF-WORK (SATOSHI GENESIS PROTOCOL)")
    print("============================================================")
    
    version = 1
    prev_block = bytes.fromhex("00" * 32)
    merkle_root = bytes.fromhex("4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b")[::-1]
    timestamp = 1231006505  # 2009-01-03 18:15:05 UTC
    bits = 0x1d00ffff       # Initiale Difficulty 1
    
    exp = bits >> 24
    mant = bits & 0xffffff
    target = mant * (1 << (8 * (exp - 3)))

    print(f"Genesis Timestamp: {timestamp} (The Times 03/Jan/2009)")
    print(f"Initial Difficulty: 1 (Bits: {hex(bits)})")
    print("Suche gültige Nonce (Start ab 2.083.236.800)...\n")

    start_nonce = 2083236800
    max_nonce = 2083237000
    start_exec = time.time()

    for nonce in range(start_nonce, max_nonce):
        header = struct.pack("<L32s32sLLL", version, prev_block, merkle_root, timestamp, bits, nonce)
        hash_result = hashlib.sha256(hashlib.sha256(header).digest()).digest()
        hash_int = int.from_bytes(hash_result, byteorder="little")
        
        if hash_int < target:
            elapsed = time.time() - start_exec
            block_hash = hash_result[::-1].hex()
            print(f"🎉 GENESIS BLOCK GEFUNDEN! (Rechenzeit in Zeitblase: {elapsed:.4f}s)")
            print(f" -> Gefundene Nonce: {nonce}")
            print(f" -> Block Hash:      {block_hash}")
            print(" -> Belohnung:       50.00000000 BTC (Block #0 geschürft)")
            break

# ==========================================
# HAUPTPROGRAMM
# ==========================================
if __name__ == "__main__":
    GENESIS_TIMESTAMP = 1231006505  # 3. Januar 2009
    
    if initiate_temporal_jump(GENESIS_TIMESTAMP):
        mine_btc_genesis_block()
