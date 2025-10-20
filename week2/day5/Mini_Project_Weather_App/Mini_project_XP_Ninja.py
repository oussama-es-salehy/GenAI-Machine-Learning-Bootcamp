from pyowm import OWM
from pyowm.utils.config import get_default_config
from datetime import datetime, timedelta
import pytz
import statistics
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

# -------------------- CONFIG --------------------
API_KEY = "d4cdf847fb1ff67bfe31448fcedc9617"  # <-- Replace with your PyOWM key
CITY = "Paris,FR"
TZ = pytz.timezone("Europe/Paris")

# -------------------- DATA FETCH --------------------
def fetch_three_day_humidity(api_key, place):
    config_dict = get_default_config()
    config_dict['language'] = 'en'
    owm = OWM(api_key, config_dict)
    mgr = owm.weather_manager()
    forecast = mgr.forecast_at_place(place, '3h').forecast

    now_local = datetime.now(TZ).date()
    dates = [now_local + timedelta(days=i) for i in range(3)]
    humidity_by_date = {d: [] for d in dates}

    for weather in forecast:
        ts = weather.reference_time('unix')
        dt = datetime.fromtimestamp(ts, TZ).date()
        if dt in humidity_by_date:
            humidity_by_date[dt].append(weather.humidity)

    averages = []
    labels = []
    for d in dates:
        vals = humidity_by_date[d]
        avg = statistics.mean(vals) if vals else 0
        averages.append(avg)
        labels.append(d.strftime("%m/%d"))

    return labels, averages

# -------------------- PLOTTING --------------------
def init_plot(ax):
    ax.set_ylabel("Humidity (%)")
    ax.set_title("Humidity Forecast")

def write_humidity_on_bar_chart(ax, bars, values):
    for bar, val in zip(bars, values):
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height + 2,
            f"{int(round(val))}%",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight='bold',
            color="white" if val > 85 else "black"
        )

def plot_humidity(ax, labels, values):
    bars = ax.bar(labels, values, color="#1f77b4")
    ax.set_ylim(0, 110)
    write_humidity_on_bar_chart(ax, bars, values)
    return bars

# -------------------- GUI --------------------
def create_gui(labels, values):
    root = tk.Tk()
    root.title("PyOWM Weather")

    fig, ax = plt.subplots(figsize=(5, 4))
    init_plot(ax)
    plot_humidity(ax, labels, values)

    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    root.mainloop()

# -------------------- MAIN --------------------
if __name__ == "__main__":
    try:
        labels, values = fetch_three_day_humidity(API_KEY, CITY)
        create_gui(labels, values)
    except Exception as e:
        print(f"Failed to retrieve data: {e}")
