import pandas as pd

def load_dataset():

    df = pd.read_csv("ipc_sections.csv")

    # replace missing values
    df = df.fillna("")

    sections = df["Section"].astype(str).str.replace("IPC_", "").tolist()

    offenses = df["Offense"].astype(str).tolist()
    descriptions = df["Description"].astype(str).tolist()
    punishments = df["Punishment"].astype(str).tolist()

    # fix empty offense values
    offenses = [
        desc if off.strip() == "" else off
        for off, desc in zip(offenses, descriptions)
    ]

    return (
        sections,
        offenses,
        descriptions,
        punishments
    )