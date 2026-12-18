import pandas as pd

df = pd.read_csv('bank-full.csv', sep=';')
df_przed = df.copy()
#polecenie 1
print(df.head()) #ile rekordów znajduje się w zbiorze
print(df.columns) #jakie są nazwy kolumn
print(df.info()) # jakie typy danych zostały rozpoznane przez Panda


#polecenie 2
print(df.isnull().sum()) # jest napisane że w tabeli niema żadnych braków      
df = df.fillna(0) 
print(df.isnull().mean() * 100) #wyświetli że 0 procent

#polecenie 3
print(df.duplicated().sum()) #nie ma żadnych duplikatów

#polecenie 4
print(df["job"].unique()) #wyświetliłem wszystkie unikalne zawody

categorical_cols = ['job', 'marital', 'education', 'default', 'housing', 'loan', 'contact', 'month', 'poutcome', 'y']
df[categorical_cols] = df[categorical_cols].astype('category')
print(pd.api.types.is_integer_dtype(df["age"]))
print(pd.api.types.is_string_dtype(df["education"]))
print(pd.api.types.is_datetime64_any_dtype(df["day"])) # otrzymujemy false ponieważ mamy day i month rozdzielnie

#polecenie 5
print(df[["age", "balance", "duration"]].describe())
# age – minimalny wiek to 18 lat, a maksymalny to 95, co jest w pełni poprawne.
# duration – minimalny czas połączenia wynosi 0 sekund, nie ma wartości ujemnych.
# balance – ujemny stan konta (minimalnie -8019) nie jest błędem, lecz oznacza zadłużenie klienta

#polecenie 6
print(df[(df["age"] < 18) | (df["age"] > 100)])


#polecenie 7
print(df["balance"].describe())
Q1 = df["balance"].quantile(0.25)
Q3 = df["balance"].quantile(0.75)
IQR = Q3 - Q1
dolna_granica = Q1 - 1.5 * IQR
gorna_granica = Q3 + 1.5 * IQR
odstajace = df[(df["balance"] < dolna_granica) | (df["balance"] > gorna_granica)]
print(f"Кількість викидів: {len(odstajace)}")
print(odstajace[["balance"]])

df.to_csv("bank-full_clean.csv", index=False, sep=";")
