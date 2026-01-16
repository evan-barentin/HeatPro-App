<div style="text-align:center">
<img style="height: 5cm;" alt="HeatPro App logo" src=logo/heatpro_app_logo.png>
</div>

Streamlit App based on <a href='https://github.com/CEA-Liten/HeatPro'>HeatPro</a>. The app aims to demonstrate HeatPro tool box by automating some process with a nice interface. HeatPro is usefull to generate hourly features like heat demand by sector or district heating network temperature from aggregate data.

To run the app, we recommend to use `uv` as python project manager:

```sh
pip install uv
```

Then you only need enter these commands to install dependencies and to launch the app:

```sh
uv sync
uv run streamlit run app.py
```
