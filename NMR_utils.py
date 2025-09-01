import json
import matplotlib.pyplot as plt

# ---------- Funciones de carga y parseo ----------


def load_nmr_data(json_path="nmr_data.json"):
    """Carga el JSON con los datos de los grupos químicos"""
    with open(json_path) as f:
        return json.load(f)


def parse_molecule(formula):
    """
    Convierte una fórmula simple en lista de grupos.
    Ej: "CH3-CH2-OH" -> ["CH3", "CH2", "OH"]
    """
    return formula.split("-")

# ---------- Funciones de predicción ----------


def predict_H_signals(groups, nmr_data):
    """
    Devuelve lista de señales 1H a partir de los grupos.
    Cada señal: {"group": str, "shift": float, "mult": str, "H_count": int}
    """
    signals = []
    for group in groups:
        if group in nmr_data and nmr_data[group]["H_shift"] is not None:
            data = nmr_data[group]
            mult = data.get("H_mult") or "s"  # fallback singlete si None
            signals.append({
                "group": group,
                "shift": data["H_shift"],
                "mult": mult,
                "H_count": data["H_count"]
            })
    return signals


def predict_C_signals(groups, nmr_data):
    """
    Devuelve lista de señales 13C a partir de los grupos.
    Cada señal: {"group": str, "shift": float, "H_count": int}
    """
    signals = []
    for group in groups:
        if group in nmr_data and nmr_data[group]["C_shift"] is not None:
            data = nmr_data[group]
            signals.append({
                "group": group,
                "shift": data["C_shift"],
                "H_count": data["H_count"]
            })
    return signals

# ---------- Funciones de visualización ----------


def plot_H_NMR(signals):
    """Dibuja un espectro 1H NMR con multiplicidad simulada y alturas según regla de Pascal"""
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(10, 4))
    spacing = 0.02  # separación entre líneas de un multiplete

    for sig in signals:
        x = sig["shift"]
        H_count = sig["H_count"]
        mult = sig["mult"]

        # Desplazamientos para cada línea según multiplicidad
        if mult == "s":
            offsets = [0]
        elif mult == "d":
            offsets = [-spacing, spacing]
        elif mult == "t":
            offsets = [-spacing, 0, spacing]
        elif mult == "q":
            offsets = [-1.5*spacing, -0.5*spacing, 0.5*spacing, 1.5*spacing]
        elif mult == "m":
            offsets = [-2*spacing, -spacing, 0, spacing, 2*spacing]
        else:
            offsets = [0]

        # Alturas según regla de Pascal (proporcional a H_count)
        if mult == "s":
            heights = [H_count]
        elif mult == "d":
            heights = [0.5*H_count, 0.5*H_count]
        elif mult == "t":
            heights = [0.25*H_count, 0.5*H_count, 0.25*H_count]
        elif mult == "q":
            heights = [0.125*H_count, 0.375*H_count,
                       0.375*H_count, 0.125*H_count]
        elif mult == "m":
            heights = [0.2*H_count, 0.4*H_count,
                       0.6*H_count, 0.4*H_count, 0.2*H_count]
        else:
            heights = [H_count]

        # Dibujar cada línea con su altura
        for off, h in zip(offsets, heights):
            ax.vlines(x + off, 0, h, color="blue", lw=2)

        # Etiqueta del grupo encima
        ax.text(x, max(heights) + 0.1, f'{sig["group"]}', ha='center')

    ax.set_xlabel("ppm")
    ax.set_ylabel("Intensity (H)")
    ax.invert_xaxis()
    ax.set_title("¹H NMR Spectrum (simulated multiplicity)")
    plt.show()


def plot_C_NMR(signals):
    """Dibuja un espectro simplificado de 13C NMR"""
    fig, ax = plt.subplots(figsize=(10, 4))
    for sig in signals:
        # para 13C representamos todas las señales con la misma altura
        ax.vlines(sig["shift"], 0, 1, color="green", lw=2)
        ax.text(sig["shift"], 1.05, f'{sig["group"]}', ha='center')
    ax.set_xlabel("ppm")
    ax.set_ylabel("Signal")
    ax.invert_xaxis()
    ax.set_title("¹³C NMR Spectrum")
    plt.show()
