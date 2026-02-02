import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

name = "rmsd_ubiquitin_"
replica = 5

df = pd.DataFrame()

# charge data of differents md, example water model.
# if you charge different md data copy the next code and modify the 
for N in range(1, replica+1, 1):
    df_N = pd.read_csv(name+str(N)+"_500ns.dat", sep='\\s+', names=["Frames", "RMSD"], comment="#")
    df_N["replica"] = N
    df_N["Water model"] = "TIP3P" #change name of variable 
    df = pd.concat([df, df_N])

df["Time_ns"] = df["Frames"]*2E-06*10000 # correction depending of time step used


sns.set_theme(style="ticks", palette="Set1_d", font_scale=1.5)
sns.color_palette(palette='Set1')
ax = sns.lineplot(
        data=df, #.iloc[::100, :], #density of points
        x="Time_ns",
        y="RMSD",
        #hue="replica", #activate depending if you want media or independent replica graph
        palette="Reds_d",
        errorbar="sd"
        )


plt.xlabel("Time (ns)")
ax.set_ylabel(r"$C_{\alpha}$ RMSD ($\AA)$")

plt.xlim([0, 500])
plt.ylim([0, 3])


plt.savefig("rmsd_ubiquitin_500ns_TIP3P.svg")
plt.tight_layout()
plt.show()

