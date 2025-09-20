import streamlit as st

import pandas as pd
from openia import OpenIA



df = pd.read_csv('Oceonografia.csv')

def main():



  st.title("Proyecto Memoria")

  st.header("Datafreme:")
  st.dataframe(df)


if __name__== '__main__':
    main()