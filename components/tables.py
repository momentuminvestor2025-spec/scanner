import streamlit as st
import pandas as pd
from st_aggrid import AgGrid, GridOptionsBuilder, GridUpdateMode

def render_table(df: pd.DataFrame, height: int = 520):
    gb = GridOptionsBuilder.from_dataframe(df)
    gb.configure_default_column(filter=True, sortable=True, resizable=True)
    gb.configure_pagination(enabled=True, paginationAutoPageSize=False, paginationPageSize=20)
    gb.configure_selection('single')
    grid = AgGrid(df, gridOptions=gb.build(), theme='streamlit', height=height, update_mode=GridUpdateMode.SELECTION_CHANGED)
    return grid
