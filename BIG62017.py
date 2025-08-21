import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA # noqa F401
merged_data = pd.read_csv("merged_data.csv")
filtered_data = merged_data[(merged_data["season"] == 2017) &
                            (merged_data["league"] == "GB1")]
filtered_data = filtered_data.drop_duplicates(subset="PLAYER", keep="first")
filtered_data.to_csv("filtered_2017.csv", index=False)
top_player_g = filtered_data[filtered_data["G"] == filtered_data["G"].max()]
top_player_asst = filtered_data[filtered_data["ASST"] ==
                                filtered_data["ASST"].max()]
largest_fee = filtered_data[filtered_data["transfer_fee_amnt"] ==
                            filtered_data["transfer_fee_amnt"].max()]
print(top_player_g)
print(top_player_asst)
print(largest_fee)

filtered_data = filtered_data.dropna(subset=["transfer_fee_amnt", "G"])
filtered_data = filtered_data[filtered_data["transfer_fee_amnt"] > 0]
top10 = filtered_data.sort_values(by="transfer_fee_amnt",
                                  ascending=False).head(10)

plt.figure(figsize=(20, 15))
plt.scatter(top10["G"], top10["transfer_fee_amnt"], alpha=0.7)

for i in range(len(top10)):
    plt.text(top10["G"].iloc[i] + 0.2,
             top10["transfer_fee_amnt"].iloc[i],
             top10["PLAYER"].iloc[i],
             fontsize=5)


plt.title("Transfer Value VS Goals Scored:Top 10(2017)")
plt.xlabel("Goals Scored")
plt.xlim(0, 25)
plt.ylabel("Transfer Value(in millions)")
plt.grid(True)
plt.tight_layout()
plt.savefig("goals_vs_value_2017.png")

filtered_data = filtered_data.dropna(subset=["transfer_fee_amnt", "GP"])
filtered_data = filtered_data[filtered_data["transfer_fee_amnt"] > 0]
top10 = filtered_data.sort_values(by="transfer_fee_amnt",
                                  ascending=False).head(10)

plt.figure(figsize=(20, 15))
plt.scatter(top10["GP"], top10["transfer_fee_amnt"], alpha=0.7)

for i in range(len(top10)):
    plt.text(top10["GP"].iloc[i] + 0.2,
             top10["transfer_fee_amnt"].iloc[i],
             top10["PLAYER"].iloc[i],
             fontsize=5)


plt.title("Transfer Value VS Games Played:Top 10(2017)")
plt.xlabel("Games Played")
plt.xlim(0, 40)
plt.ylabel("Transfer Value(in millions)")
plt.grid(True)
plt.tight_layout()
plt.savefig("games_vs_value_2017.png")
plt.show()


# Filtering data for ARIMA model fitting
df_2017 = merged_data[merged_data["season"] == 2017]
top_scorer = df_2017.sort_values("G", ascending=False).iloc[0]
top_player_name = top_scorer["PLAYER"]
player_goals_by_year = merged_data[merged_data["PLAYER"] == top_player_name].groupby("season")["G"].sum()
player_goals_by_year.index = pd.to_datetime(player_goals_by_year.index, format='%Y')
