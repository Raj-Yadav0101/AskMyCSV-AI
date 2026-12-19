import streamlit as st
import pandas as p
from Gemi_module import analyze_data
#creating a simple webpage to upload the file
st.title("AskMyCSV AI")
st.write("Upload your CSV file to analyze your data.")

uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])
st.write(uploaded_file)

#if uploaded_file is not none then use pandas and do some staff
if uploaded_file is not None:
    try:
     df = p.read_csv(uploaded_file)

     st.dataframe(df)
     st.write(df.head())
     st.write("NUMBER TO ROW AND COLUMN")
     st.write(df.shape)

     st.write(df.columns.tolist())

     #This automatically calculates a statistical summary of numerical columns by default when numerical columns are present.
     st.write(df.describe())
     #This counts the number of missing values in each column.
     st.write(df.isnull().sum())

     #display the type of the data
     st.write(df.dtypes)

    # to display the dupilicate row having the same value

     if df.duplicated().sum()==0:
          st.write("Not a single Duplicate value found")
     else:
          st.write(df[df.duplicated()])


     #Total no of unique value in particular column
     st.write(df.nunique(dropna=False))

     #Unique values in the particular colummn 
     for i in df.columns.tolist():
          st.write(i,df[i].unique())

     #using Ai function written in another self written module
     
     question = st.text_input("Ask about your dataset")
     
     if st.button("Ask AI") and question.strip():
                answer = analyze_data(df, question)
                st.write(answer)
    except Exception as a:
        print(a)

        
    finally:
        st.write("THANKS FOR CHOOSING THIS PLATFORM")

  

