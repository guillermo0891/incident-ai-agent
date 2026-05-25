import pandas as pd
import plotly.express as px

def plot_tickets_over_time(df: pd.DataFrame, freq="M", category_col="categoria"):
    df = df.copy()
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df = df.dropna(subset=["fecha"])
    if category_col not in df.columns:
        df[category_col] = "unknown"
    agg = df.groupby([pd.Grouper(key="fecha", freq=freq), category_col]).size().reset_index(name="count")
    if agg.empty:
        # return empty figure with message
        fig = px.line(title="No hay datos para graficar")
        return fig
    fig = px.line(agg, x="fecha", y="count", color=category_col, title="Tickets over time")
    return fig

def plot_time_to_resolve(df: pd.DataFrame):
    df = df.dropna(subset=["fecha", "fecha_cierre"]).copy()
    df["tt_resolve"] = (df["fecha_cierre"] - df["fecha"]).dt.total_seconds() / 3600
    agg = df.groupby(pd.Grouper(key="fecha", freq="M"))["tt_resolve"].median().reset_index()
    fig = px.bar(agg, x="fecha", y="tt_resolve", title="Median time to resolve (hours)")
    return fig